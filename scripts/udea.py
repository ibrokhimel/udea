"""udea - the UDEA LMS in your console. Run with no command for the full-screen menu.

  udea login | logout | whoami        sign in once; only the session token is saved
  udea today | week                   timetable
  udea dates                          upcoming dates and assessment schedule
  udea grades | attendance            marks per assessment, absence hours
  udea modules                        numbered module list
  udea lessons MODULE                 numbered materials for a module (number or code)
  udea get MODULE FILE [--no-open]    download a material (videos too), then open it
  udea assessments MODULE             numbered assessments; shows which accept uploads
  udea submit MODULE N FILE...        upload coursework to assessment N (asks you to type yes)
  udea sync [--check] [--deep] ...    bulk material sync with version backups
  udea export                         personal AI-context export (local only)
  udea term [YEAR_ID SEMESTER|clear]  list terms, or choose one for every command
  udea folder [PATH] [--open]         show or choose where downloads go
"""
from pathlib import Path
import argparse
import getpass
import json
import os
import sys

import udea_api
import udea_views as views


def destination():
    import udea_manager
    settings = udea_manager.read_json(udea_manager.default_config(), {})
    return udea_manager.validate_destination(str(settings.get('destination') or Path.home() / 'Documents/UDEA-LMS-Synced'))


def dashboard(api):
    data = api.get('dashboard/v2/student', udea_api.term_params())
    if not isinstance(data, dict):
        raise RuntimeError('LMS returned an unexpected dashboard.')
    return data


def module_items(api, module):
    import refresh_materials as refresh
    payload = [{'module': module['title'], 'assessment_criteria': module.get('assessment_criteria'),
                'lessons': api.get('lesson/all', {'ccls_module_id': module['id']}),
                'info': api.get('cclsmodule/' + str(module['id']))}]
    items, _ = refresh.inventory(payload)
    return refresh.prepare_items(items)


def cmd_login(args, api, out):
    username = args.username or input('UDEA login (student ID): ').strip()
    session = udea_api.login(username, getpass.getpass('Password (hidden): '))
    out('Signed in as ' + session['username'] + '. Only the session token was saved; your password was not.')


def cmd_logout(args, api, out):
    udea_api.clear_session()
    out('Signed out. Saved session token removed.')


def cmd_whoami(args, api, out):
    info = views.obj(dashboard(api).get('account_info'))
    name = ' '.join(views.text(info.get(k), '') for k in ('firstname', 'lastname')).strip()
    out(views.text(name) + '  (' + views.text(info.get('username')) + ')  group ' +
        views.text(views.obj(info.get('group')).get('title')))


def cmd_get(args, api, out):
    import refresh_materials as refresh
    module = views.pick_module(dashboard(api), args.module)
    items = module_items(api, module)
    if not 1 <= args.file <= len(items):
        raise ValueError('File number out of range; see `udea lessons ' + str(args.module) + '`.')
    item = items[args.file - 1]
    root = destination()
    manifest_path = root / '_sync/manifest.json'
    manifest = json.loads(manifest_path.read_text(encoding='utf-8')) if manifest_path.exists() else {}
    out('Downloading ' + item['name'] + ' ...')
    result = refresh.transfer(item, manifest.get(item['key']), root)
    manifest[item['key']] = result
    refresh.save_json(manifest_path, manifest)
    path = root / item['path']
    out(result['status'] + ': ' + str(path))
    if not args.no_open:
        os.startfile(str(path)) if hasattr(os, 'startfile') else out('Open it from: ' + str(path))


def cmd_assessments(args, api, out):
    out(views.assessments(views.pick_module(dashboard(api), args.module)))


def cmd_submit(args, api, out, confirm=None):
    module = views.pick_module(dashboard(api), args.module)
    assessment = views.pick_assessment(module, args.assessment)
    label = views.text(views.obj(assessment.get('component_type')).get('label'))
    if not views.can_submit(assessment):
        raise ValueError(label + ' has no upload box on the LMS.')
    files = [Path(f).expanduser().resolve() for f in args.files]
    for f in files:
        if not f.is_file() or f.stat().st_size == 0:
            raise ValueError('Not a non-empty file: ' + str(f))
    attempt = assessment.get('current_attempt')
    out('About to SUBMIT to the LMS:')
    out('  Module:     ' + views.module_label(module))
    out('  Assessment: ' + label + '  (weight ' + views.text(assessment.get('weight')) + ', attempt ' + views.text(attempt) + ')')
    for f in files:
        out('  File:       ' + str(f) + '  (' + views.human(f.stat().st_size) + ')')
    out('This uses a best reading of the LMS website; check the submission on the LMS afterwards.')
    try:
        answer = (confirm or input)('Type yes to submit: ')
    except EOFError:
        answer = ''
    if answer.strip().lower() != 'yes':
        out('Not submitted.')
        return
    sources, reply = udea_api.submit_assessment(api, assessment.get('id'), attempt, files)
    message = reply.get('message') if isinstance(reply, dict) else None
    out('Submitted ' + str(len(sources)) + ' file(s).' + (' LMS says: ' + str(message)[:200] if message else ''))
    out('Verify it on the LMS: open the module, then this assessment, and check "your uploaded assessments".')


def cmd_folder(args, api, out):
    import udea_manager
    if args.path:
        folder = udea_manager.validate_destination(args.path)
        udea_manager.save_destination(folder)
        out('Downloads will go to ' + str(folder) + '. Files already in the old folder were not moved.')
    else:
        out('Downloads go to ' + str(destination()))
    if args.open:
        folder = destination()
        folder.mkdir(parents=True, exist_ok=True)
        os.startfile(str(folder)) if hasattr(os, 'startfile') else out(str(folder))


def cmd_term(args, api, out):
    import udea_manager
    config = udea_manager.default_config()
    settings = udea_manager.read_json(config, {})
    if args.values == ['clear']:
        settings.pop('term', None)
    elif len(args.values) == 2 and udea_api.valid_term(*args.values):
        settings['term'] = {'academic_year_id': args.values[0], 'semester': args.values[1]}
    elif args.values:
        raise ValueError('Use: udea term YEAR_ID SEMESTER   or   udea term clear')
    if args.values:
        import refresh_materials as refresh
        refresh.save_json(config, settings)
    term = udea_api.term_params(config)
    out('Term: ' + ('academic year id ' + term['academic_year_id'] + ', semester ' + term['semester']
                    if term else 'current (LMS default)'))
    if not args.values:
        api = udea_api.client()
        for title, path in (('Academic years', 'academicyear/all'), ('Semesters', 'semester/all')):
            found = [views.obj(x) for x in listing(api.get(path))]
            out('\n' + title + '\n' + views.table(['Id', 'Name'], [
                (x.get('id'), x.get('name') or x.get('title') or x.get('semester_title') or x.get('short_name')) for x in found]))


def listing(data):
    """Rows from a list response or a common {data|results|items: [...]} wrapper."""
    if isinstance(data, dict):
        data = next((data[k] for k in ('data', 'results', 'items') if isinstance(data.get(k), list)), [])
    return data if isinstance(data, list) else []


def view(render):
    return lambda args, api, out: out(render(dashboard(api)))


COMMANDS = {
    'login': cmd_login, 'logout': cmd_logout, 'whoami': cmd_whoami,
    'today': lambda args, api, out: out(views.timetable(dashboard(api), today_only=True)),
    'week': view(views.timetable), 'dates': view(views.dates), 'grades': view(views.grades),
    'attendance': view(views.attendance), 'modules': view(views.modules),
    'lessons': lambda args, api, out: out(views.files(module_items(api, views.pick_module(dashboard(api), args.module)))),
    'get': cmd_get, 'term': cmd_term, 'folder': cmd_folder,
    'assessments': cmd_assessments, 'submit': cmd_submit,
}
OFFLINE = {'login', 'logout', 'term', 'folder'}


def parser():
    p = argparse.ArgumentParser(prog='udea', description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest='command')
    sub.add_parser('login').add_argument('username', nargs='?')
    for name in ('logout', 'whoami', 'today', 'week', 'dates', 'grades', 'attendance', 'modules'):
        sub.add_parser(name)
    sub.add_parser('lessons').add_argument('module')
    g = sub.add_parser('get')
    g.add_argument('module')
    g.add_argument('file', type=int)
    g.add_argument('--no-open', action='store_true', help='download only')
    sub.add_parser('assessments').add_argument('module')
    s = sub.add_parser('submit')
    s.add_argument('module')
    s.add_argument('assessment', type=int)
    s.add_argument('files', nargs='+')
    sub.add_parser('term').add_argument('values', nargs='*')
    f = sub.add_parser('folder')
    f.add_argument('path', nargs='?', help='absolute folder outside this repository')
    f.add_argument('--open', action='store_true', help='open it in Explorer')
    sub.add_parser('sync', add_help=False)
    sub.add_parser('export', add_help=False)
    return p


def main(argv=None, out=print):
    argv = sys.argv[1:] if argv is None else argv
    if not argv:
        import udea_tui
        return udea_tui.main([])
    if argv[0] == 'sync':
        import refresh_materials
        rest = argv[1:]
        return refresh_materials.main(rest if '--output' in rest else ['--output', str(destination()), *rest])
    if argv[0] == 'export':
        import university_sync
        return university_sync.main(argv[1:])
    args = parser().parse_args(argv)
    try:
        api = None if args.command in OFFLINE else udea_api.client()
        COMMANDS[args.command](args, api, out)
        return 0
    except KeyboardInterrupt:
        return 130
    except (RuntimeError, ValueError, OSError) as e:
        print(str(e), file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
