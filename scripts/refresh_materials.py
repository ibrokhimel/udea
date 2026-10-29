"""Incremental UDEA downloader. Passwords are never stored.
Run: python scripts/refresh_materials.py [--check] [--limit N] [--deep]
Requires a console session from `udea login`; no browser is used.
"""
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.parse import urlparse
import argparse, hashlib, json, os, re, shutil, sys, time
from datetime import datetime, timezone
import udea_api


def safe(value):
    text = re.sub(r'[<>:"/\\|?*\x00-\x1f]', '_', str(value)).strip().rstrip('.')
    if text in ('', '.', '..'): return 'unnamed'
    if text.split('.')[0].upper() in {'CON','PRN','AUX','NUL',*(f'COM{i}' for i in range(1,10)),*(f'LPT{i}' for i in range(1,10))}: text='_'+text
    return text[:160]


def digest(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda:f.read(1048576), b''):h.update(block)
    return h.hexdigest()


def save_json(path, data):
    path.parent.mkdir(parents=True,exist_ok=True)
    tmp=path.with_suffix(path.suffix+'.tmp')
    tmp.write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8')
    tmp.replace(path)


def inventory(payload):
    found={}
    links=[]
    def walk(obj,module,folder):
        if isinstance(obj,list):
            for x in obj:walk(x,module,folder)
        elif isinstance(obj,dict):
            url=obj.get('original_url'); name=obj.get('original_name')
            if url and name:
                parsed=urlparse(url)
                if parsed.scheme!='https' or parsed.hostname!='api.edulab.app':
                    raise ValueError('Unexpected file server; refusing URL')
                # Stable material IDs detect renames; URL hash fallback for ID-less objects.
                key=module+'|'+folder+'|'+str(obj.get('id') or hashlib.sha256(url.encode()).hexdigest())
                found[key]={'key':key,'module':module,'folder':folder,'name':safe(name),'url':url,'listed_size':obj.get('file_size')}
                return
            for v in obj.values():
                if isinstance(v,(dict,list)):walk(v,module,folder)
    for m in payload:
        module=safe(m['module'])
        for lesson in m['lessons']:
            folder=f"{int(lesson.get('priority') or 0):02d} {safe(lesson['name'])}"
            walk(lesson,module,folder)
            if lesson.get('urls'):links.append({'module':module,'lesson':folder,'urls':lesson['urls']})
        walk(m.get('info'),module,'Module info')
        walk(m.get('assessment_criteria'),module,'Assessment materials')
    return list(found.values()),links


def transfer(item, old, root, deep=False):
    """Conditional HTTP GET; no reliable validators => compare full content SHA-256.
    Never trust LMS-listed sizes as actual response lengths. Preserve replaced content.
    """
    old=old or {}
    path=root/item['path']; path.parent.mkdir(parents=True,exist_ok=True)
    intact=path.exists() and old.get('sha256')==digest(path)
    headers={'User-Agent':'UDEA-Personal-Materials-Refresh/1.0','Accept-Encoding':'identity'}
    if not deep and intact and old.get('url')==item['url']:
        if old.get('etag'):headers['If-None-Match']=old['etag']
        elif old.get('last_modified'):headers['If-Modified-Since']=old['last_modified']
    from urllib.error import HTTPError
    try:
        response=urlopen(Request(item['url'],headers=headers),timeout=90)
    except HTTPError as e:
        if e.code==304 and intact:return dict(old,**item,status='unchanged')
        raise
    import tempfile
    fd, name = tempfile.mkstemp(prefix='.udea-transfer-', suffix='.part', dir=path.parent)
    os.close(fd)
    tmp = Path(name)
    try:
        with response as r,tmp.open('wb') as f:
            content_type=r.headers.get('Content-Type','')
            if 'text/html' in content_type.lower() and path.suffix.lower() not in {'.html','.htm'}:raise ValueError('Server returned HTML instead of material')
            expected=r.headers.get('Content-Length'); count=0
            for block in iter(lambda:r.read(1048576),b''): f.write(block);count+=len(block)
            if count==0 or (expected and count!=int(expected)):raise ValueError('Empty or incomplete response')
            meta={'etag':r.headers.get('ETag'),'last_modified':r.headers.get('Last-Modified')}
        sha=digest(tmp)
        changed=not path.exists() or digest(path)!=sha
        if changed:
            if path.exists():
                version=root/'_versions'/datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')/item['path']
                version.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(path,version)
            os.replace(tmp,path)
        else:tmp.unlink()
        return dict(item,**meta,sha256=sha,bytes=count,status=('updated' if old else 'new') if changed else 'unchanged')
    finally:
        if tmp.exists():tmp.unlink()


def read_lms(api):
    """Modules, lessons and module info for the selected term, straight from the API."""
    dashboard = api.get('dashboard/v2/student', udea_api.term_params())
    if not isinstance(dashboard, dict) or not isinstance(dashboard.get('modules'), list) or not dashboard['modules']:
        raise RuntimeError('No modules returned for this term.')
    return [{'module': m['title'], 'assessment_criteria': m.get('assessment_criteria'),
             'lessons': api.get('lesson/all', {'ccls_module_id': m['id']}),
             'info': api.get('cclsmodule/' + str(m['id']))} for m in dashboard['modules']]


def prepare_items(items):
    used = {}
    for x in items:
        rel = '/'.join([x['module'], x['folder'], x['name']])
        if rel.casefold() in used and used[rel.casefold()] != x['key']:
            p = Path(rel)
            rel = str(p.with_name(p.stem + '__' + hashlib.sha256(x['key'].encode()).hexdigest()[:8] + p.suffix)).replace('\\', '/')
        used[rel.casefold()] = x['key']
        x['path'] = rel
    return items


def collect_inventory(root, api=None):
    """Read LMS metadata, replacing the cache only after validation succeeds."""
    state = root / '_sync'
    state.mkdir(parents=True, exist_ok=True)
    payload = read_lms(api or udea_api.client())
    try:
        items, links = inventory(payload)
        if not payload:
            raise ValueError('empty inventory')
        prepare_items(items)
    except (ValueError, KeyError, TypeError):
        raise RuntimeError('LMS returned invalid inventory; cached inventory preserved.') from None
    save_json(state / 'inventory-latest.json', payload)
    return items, links


def metadata_diff(items, previous):
    current = {x['key']: x for x in items}
    old = {x['key']: x for x in previous}
    fields = ('module', 'folder', 'name', 'url', 'listed_size')
    return {'new': sorted(current.keys() - old.keys()),
            'changed': sorted(k for k in current.keys() & old.keys()
                              if any(current[k].get(f) != old[k].get(f) for f in fields)),
            'no_longer_listed': sorted(old.keys() - current.keys())}


def download_batch(items, root, deep=False, output=print):
    """Checkpoint every completed entry; interrupted transfers clean their .part files."""
    state = root / '_sync'
    state.mkdir(parents=True, exist_ok=True)
    lock = state / 'running.lock'
    try:
        fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
    except FileExistsError:
        raise RuntimeError('Refresh already running, or stale _sync/running.lock exists. Check before removing it.') from None
    os.close(fd)
    results, errors = [], []
    cancelled = False
    try:
        manifest = state / 'manifest.json'
        old = json.loads(manifest.read_text(encoding='utf-8')) if manifest.exists() else {}
        try:
            for i, x in enumerate(items, 1):
                output(f"[{i}/{len(items)}] {x['module']} / {x['name']} (Ctrl+C to cancel)")
                for attempt in range(3):
                    try:
                        r = transfer(x, old.get(x['key']), root, deep)
                        old[x['key']] = r
                        save_json(manifest, old)
                        results.append(r)
                        output('  ' + r['status'])
                        break
                    except Exception as e:
                        if attempt == 2:
                            errors.append({'path': x['path'], 'error': str(e)})
                            output('  FAILED: ' + str(e))
                        else:
                            time.sleep(attempt + 1)
        except KeyboardInterrupt:
            cancelled = True
            save_json(manifest, old)
            output('Cancelled safely. Completed entries saved; rerun to resume.')
        counts = {s: sum(r['status'] == s for r in results) for s in ('new', 'updated', 'unchanged')}
        report = {'counts': counts, 'failed': errors, 'cancelled': cancelled,
                  'processed': len(results), 'selected': len(items), 'deep': deep,
                  'checked_at': datetime.now(timezone.utc).isoformat()}
        save_json(state / 'last-run.json', report)
        return report
    finally:
        lock.unlink(missing_ok=True)


VIDEO_TYPES = {'.mp4', '.mkv', '.mov', '.avi', '.webm', '.wmv', '.m4v', '.mpeg', '.mpg'}


def filter_items(items, modules, exclude_videos=False):
    return [x for x in items if x['module'] in modules and not
            (exclude_videos and Path(x['name']).suffix.lower() in VIDEO_TYPES)]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--output', type=Path, default=Path.home() / 'Documents' / 'UDEA-LMS-Synced')
    ap.add_argument('--check', action='store_true', help='metadata inventory only; no material downloads')
    ap.add_argument('--deep', action='store_true', help='ignore HTTP validators; transfer full contents')
    ap.add_argument('--limit', type=int, help='maximum materials to process (testing)')
    ap.add_argument('--module', action='append', help='exact module name; repeat for multiple modules')
    ap.add_argument('--exclude-videos', action='store_true')
    args = ap.parse_args(argv)
    if args.limit is not None and args.limit < 0:
        ap.error('--limit must be nonnegative')
    root = args.output.resolve()
    state = root / '_sync'
    source = state / 'inventory-latest.json'
    previous, _ = inventory(json.loads(source.read_text(encoding='utf-8'))) if source.exists() else ([], [])
    items, links = collect_inventory(root)
    modules = sorted({x['module'] for x in items})
    if args.module and set(args.module) - set(modules):
        ap.error('Unknown module; use exact names from the manager statistics.')
    diff = metadata_diff(items, previous)
    save_json(state / 'external-links.json', links)
    if args.check:
        report = dict(diff, files=len(items), metadata_only=True,
                      checked_at=datetime.now(timezone.utc).isoformat())
        save_json(state / 'check.json', report)
        print('Metadata only; no remote content checked. No files deleted.')
        print(json.dumps(report, indent=2))
        return 0
    chosen = filter_items(items, args.module or modules, args.exclude_videos)
    if args.limit is not None:
        chosen = chosen[:args.limit]
    report = download_batch(chosen, root, deep=args.deep)
    report['no_longer_listed'] = diff['no_longer_listed']
    save_json(state / 'last-run.json', report)
    print(json.dumps(report, indent=2))
    print('Destination:', root)
    return 130 if report['cancelled'] else (1 if report['failed'] else 0)


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except KeyboardInterrupt:
        print('Cancelled before transfers started. Cached inventory preserved.')
        raise SystemExit(130)
    except (RuntimeError, OSError, ValueError) as e:
        print(str(e), file=sys.stderr)
        raise SystemExit(1)
