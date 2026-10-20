"""Interactive UDEA materials control panel; no work starts automatically."""
from pathlib import Path
from collections import Counter
import json
import os
import time
import refresh_materials as refresh


def read_json(path, default):
    return json.loads(path.read_text(encoding='utf-8')) if path.exists() else default


def cache_label(root):
    source = root / '_sync/inventory-latest.json'
    if not source.exists():
        return 'Cached inventory: not available (LMS counts unknown)'
    age = max(0, int(time.time() - source.stat().st_mtime))
    return f'Cached inventory: {age} seconds old; metadata only, not a content check'


def module_stats(root, items, manifest):
    stats = {}
    for module in sorted({x['module'] for x in (items or [])} | {x['module'] for x in manifest.values()}):
        entries = [x for x in manifest.values() if x['module'] == module]
        existing = [x for x in entries if (root / x['path']).is_file()]
        paths = {root / x['path'] for x in existing}
        stats[module] = {'lms_entries': sum(x['module'] == module for x in items) if items is not None else None,
                         'local_entries': len(existing), 'local_files': len(paths),
                         'disk_bytes': sum(p.stat().st_size for p in paths),
                         'unique_sha256': len({refresh.digest(p) for p in paths}),
                         'types': dict(Counter(p.suffix.lower() or '(no extension)' for p in paths))}
    return stats

VIDEO_TYPES = {'.mp4', '.mkv', '.mov', '.avi', '.webm', '.wmv', '.m4v', '.mpeg', '.mpg'}


def select_modules(text, modules):
    if text.strip().lower() == 'all':
        return list(modules)
    try:
        numbers = [int(x.strip()) for x in text.split(',')]
    except ValueError:
        raise ValueError('Use module numbers separated by commas, or all.') from None
    if not numbers or any(n < 1 or n > len(modules) for n in numbers):
        raise ValueError('Module number out of range.')
    return [modules[n - 1] for n in dict.fromkeys(numbers)]


def filter_items(items, modules, exclude_videos=False):
    return [x for x in items if x['module'] in modules and not
            (exclude_videos and Path(x['name']).suffix.lower() in VIDEO_TYPES)]


def chrome_executable():
    candidates = [Path(os.environ.get(base, '')) / 'Google/Chrome/Application/chrome.exe'
                  for base in ('PROGRAMFILES', 'PROGRAMFILES(X86)', 'LOCALAPPDATA') if os.environ.get(base)]
    for candidate in candidates:
        if candidate.is_file():
            return str(candidate)
    detected = refresh.shutil.which('chrome')
    if detected:
        return detected
    raise RuntimeError('Google Chrome was not found. Install Chrome or add it to PATH.')


def open_user_chrome():
    """Use Chrome's normal launcher and existing profile, never an automation profile."""
    return refresh.subprocess.Popen([chrome_executable(), '--new-tab', 'https://lms.udea.uz/dashboard'])


LOGIN_OPEN = """# Legacy browser snippet; normal sign-in uses open_user_chrome instead
new_tab('https://lms.udea.uz/dashboard')
wait_for_load()
"""
LOGIN_CHECK = r'''# Check authorization without returning a token or personal data
import time
pages=[t for t in cdp('Target.getTargets')['targetInfos'] if t.get('type')=='page' and t.get('url','').startswith('https://lms.udea.uz/')]
if pages:switch_tab(pages[-1]['targetId'])
if pages and js("location.hostname==='lms.udea.uz' && !location.pathname.includes('/login') && Boolean(localStorage.token)"):
    js("(()=>{window.udeaAuth=null;let x=new XMLHttpRequest();x.open('GET','https://api.edulab.app/edulab_udea/api/v1/dashboard/v2/student'+location.search);x.setRequestHeader('Authorization','Bearer '+localStorage.token);x.setRequestHeader('institution',localStorage.institution||'2');x.setRequestHeader('Accept-Language','en');x.setRequestHeader('Accept','application/json, text/plain, */*');x.onload=()=>window.udeaAuth=(x.status===200);x.onerror=()=>window.udeaAuth=false;x.send();})();void 0;")
    for _ in range(30):
        if js('window.udeaAuth!==null'):break
        time.sleep(1)
    signed=js('window.udeaAuth===true')
    js('delete window.udeaAuth;void 0;')
else:signed=False
print('UDEA_SIGNED_IN='+str(signed))
'''


def browser_command(code):
    cli = refresh.shutil.which('browser-use')
    if not cli:
        raise RuntimeError('browser-use CLI is required on this machine')
    result = refresh.subprocess.run([cli], input=code, encoding='utf-8', capture_output=True)
    if result.returncode:
        raise RuntimeError('Browser operation failed. Check Chrome connection and retry.')
    return result.stdout


def sign_in(input_fn, output):
    open_user_chrome()
    output('Enter credentials ONLY in the LMS Chrome page, never in this terminal.')
    input_fn('After manually signing in (and approving any connection prompt yourself), press Enter: ')
    signed = 'UDEA_SIGNED_IN=True' in browser_command(LOGIN_CHECK).splitlines()
    output('Signed in (checked now).' if signed else 'Not signed in, or session check failed. Try again.')
    return signed


def cached_items(root):
    items, links = refresh.inventory(read_json(root / '_sync/inventory-latest.json', []))
    return refresh.prepare_items(items), links


def download_flow(root, input_fn, output):
    if input_fn('Refresh inventory from signed-in Chrome first? [y/N]: ').strip().lower() == 'y':
        items, links = refresh.collect_inventory(root)
    else:
        items, links = cached_items(root)
    modules = sorted({x['module'] for x in items})
    if not modules:
        output('No cached inventory. Use Check updates after signing in.')
        return
    output(cache_label(root))
    for i, module in enumerate(modules, 1):
        output(f'{i} {module}')
    while True:
        try:
            selected = select_modules(input_fn('Modules (comma-separated numbers or all): '), modules)
            break
        except ValueError as e:
            output(str(e))
    exclude = input_fn('Exclude videos by filename extension? [y/N]: ').strip().lower() == 'y'
    deep = input_fn('Deep content check (full remote transfers, more bandwidth)? [y/N]: ').strip().lower() == 'y'
    chosen = filter_items(items, selected, exclude)
    sizes = [x.get('listed_size') for x in chosen]
    known = [float(n) for n in sizes if isinstance(n, (int, float)) and n >= 0]
    output(f'{len(chosen)} selected entries; LMS size estimate: {sum(known):,.0f} bytes '
           f'({len(known)}/{len(chosen)} have numeric hints). Hints are not reliable actual sizes; '
           'unchanged checks may still transfer full files.')
    output(f'Destination: {root}; mode: {"deep content check" if deep else "conditional download + SHA256"}')
    if input_fn('Type yes to start downloads: ').strip().lower() != 'yes':
        output('Downloads not started.')
        return
    refresh.save_json(root / '_sync/external-links.json', links)
    report = refresh.download_batch(chosen, root, deep=deep, output=output)
    output(json.dumps(report, indent=2))


def default_config():
    return Path(os.environ.get('LOCALAPPDATA', Path.home() / '.config')) / 'UDEA-Manager/config.json'


def validate_destination(value):
    path = Path(value).expanduser()
    if not path.is_absolute():
        raise ValueError('Destination must be an absolute path.')
    path = path.resolve()
    repo = Path(__file__).resolve().parents[1]
    if path == repo or repo in path.parents:
        raise ValueError('Keep downloaded materials and state outside this repository.')
    if path.exists() and not path.is_dir():
        raise ValueError('Destination is not a directory.')
    return path


def show_reports(root, output):
    for name in ('last-run.json', 'check.json'):
        output(name + ':')
        output(json.dumps(read_json(root / '_sync' / name, {'info': 'No report yet'}), indent=2))
    versions = root / '_versions'
    output(f'Version backups: {versions} (never deleted automatically)')
    files = sorted(p for p in versions.rglob('*') if p.is_file())
    output(f'{len(files)} backup files')
    for path in files:
        output(path.relative_to(versions).as_posix())


def run(root, input_fn=input, output=print, config_path=None):
    while True:
        output('\nUDEA Materials Manager')
        output(f'Destination: {root}')
        output('Login: not checked automatically; choose Sign in for a live status check.')
        output(cache_label(root))
        output('1 Sign in / check session\n2 Check updates (metadata only)\n3 Local statistics\n'
               '4 Download selected modules or all\n5 Open local folder\n6 Reports and version backups\n'
               '7 Change destination\n8 Sync my university context (local only)\n9 Read my AI context\n0 Exit')
        try:
            choice = input_fn('Choose: ').strip()
        except (EOFError, KeyboardInterrupt):
            return 0
        try:
            if choice == '0':
                return 0
            if choice == '1':
                sign_in(input_fn, output)
            elif choice == '2':
                previous, _ = cached_items(root)
                items, links = refresh.collect_inventory(root)
                report = dict(refresh.metadata_diff(items, previous), files=len(items), metadata_only=True,
                              checked_at=refresh.datetime.now(refresh.timezone.utc).isoformat())
                refresh.save_json(root / '_sync/check.json', report)
                refresh.save_json(root / '_sync/external-links.json', links)
                output('Metadata check only: no file contents downloaded; deep checking is separate.')
                output(json.dumps(report, indent=2))
            elif choice == '3':
                items, _ = cached_items(root)
                known_items = items if (root / '_sync/inventory-latest.json').exists() else None
                stats = module_stats(root, known_items, read_json(root / '_sync/manifest.json', {}))
                output('Local statistics (manifest-tracked files; SHA256 computed locally):')
                output(json.dumps(stats, indent=2))
            elif choice == '4':
                download_flow(root, input_fn, output)
            elif choice == '5':
                if root.is_dir():
                    os.startfile(str(root))
                else:
                    output('Destination does not exist yet. Download or change destination first.')
            elif choice == '6':
                show_reports(root, output)
            elif choice == '7':
                destination = validate_destination(input_fn('New absolute destination: ').strip())
                output('Existing folders stay untouched; no files will be moved or copied.')
                if input_fn(f'Use {destination}? Type yes: ').strip().lower() == 'yes':
                    refresh.save_json(config_path or default_config(), {'destination': str(destination)})
                    root = destination
            elif choice == '8':
                if input_fn('Export personal academic context locally (not to GitHub)? Type yes: ').strip().lower() == 'yes':
                    import university_sync
                    bundle = university_sync.sync(root)
                    output('Personal AI context saved: ' + str(bundle / 'index.md'))
            elif choice == '9':
                import university_sync
                bundle = university_sync.latest_bundle(root)
                output((bundle / 'index.md').read_text(encoding='utf-8') if bundle else 'No personal export yet. Choose Sync first.')
            else:
                output('Invalid menu choice.')
        except EOFError:
            return 0
        except KeyboardInterrupt:
            output('Cancelled. No automatic retry; choose an action when ready.')
        except (OSError, RuntimeError, ValueError, KeyError, TypeError) as e:
            output('Action failed: ' + str(e))


def main(argv=None):
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, help='override destination for this session')
    args = parser.parse_args(argv)
    config = default_config()
    try:
        settings = read_json(config, {})
        root = validate_destination(str(args.output or settings.get('destination') or
                                        Path.home() / 'Documents/UDEA-LMS-Synced'))
    except (OSError, ValueError, TypeError) as e:
        parser.error(f'Invalid destination/config: {e}. Use --output with an absolute folder.')
    return run(root, config_path=config)


if __name__ == '__main__':
    raise SystemExit(main())
