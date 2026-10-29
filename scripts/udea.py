"""udea - the UDEA LMS in your console. Run with no command for the full-screen menu.

  udea login [ID]                     sign in / add an account; only its session token is saved
  udea accounts | switch ID           saved accounts | change the active one
  udea logout [ID] [--all]            sign out of the active (or given, or every) account
  udea --account ID COMMAND ...       run one command as another saved account
  udea whoami                         name, student id and group of the active account
  udea today | week                   timetable
  udea dates                          upcoming dates and assessment schedule
  udea calendar [--month YYYY-MM]     month calendar of university events (--all: every event)
  udea grades | results               marks per assessment | credits and overall average
  udea attendance                     absence hours per module
  udea modules                        numbered module list
  udea lessons MODULE                 numbered materials for a module (number or code)
  udea get MODULE FILE [--no-open]    download a material (videos too), then open it
  udea assessments MODULE             numbered assessments; shows which accept uploads
  udea submit MODULE N FILE...        upload coursework to assessment N (asks you to type yes)
  udea library [WORDS] [--category]   search the e-library; no words lists categories
  udea book ID [--no-open]            download a library book, then open it
  udea sync [--check] [--deep] ...    bulk material sync with version backups
  udea export                         personal AI-context export (local only)
  udea term [YEAR_ID SEMESTER|clear]  list terms, or choose one for every command
  udea folder [PATH] [--open]         show or choose where downloads go

Read commands accept --json: they fetch only their own data, live, and print
{"fetched_at", "source", "data", "warnings"} for scripts and AI assistants.
"""
from datetime import datetime, timezone
from pathlib import Path
import argparse
import getpass
import json
import os
import sys

import udea_api
import udea_data as data
import udea_views as views

DASH = 'dashboard/v2/student'
WEEK_ONLY = 'Timetable covers only week_start to week_end; do not assume it repeats in other weeks.'
NOT_DEADLINES = 'Dashboard dates are LMS calendar dates; check the assessment brief for exact submission deadlines.'


def destination():
    import udea_manager
    return udea_manager.current_destination(udea_manager.default_config())


def dashboard(api):
    found = api.get(DASH, udea_api.term_params())
    if not isinstance(found, dict):
        raise RuntimeError('LMS returned an unexpected dashboard.')
    return found


def emit(args, out, source, record, render, warnings=()):
    """JSON envelope with --json, otherwise the console table."""
    if getattr(args, 'json', False):
        out(json.dumps({'fetched_at': datetime.now(timezone.utc).isoformat(timespec='seconds'), 'source': source,
                        'term': udea_api.term_params() or 'current', 'data': record, 'warnings': list(warnings)},
                       ensure_ascii=False, indent=2))
    else:
        out(render())


def module_items(api, module):
    import refresh_materials as refresh
    payload = [{'module': module['title'], 'assessment_criteria': module.get('assessment_criteria'),
                'lessons': api.get('lesson/all', {'ccls_module_id': module['id']}),
                'info': api.get('cclsmodule/' + str(module['id']))}]
    items, _ = refresh.inventory(payload)
    return refresh.prepare_items(items)


def download(item, out, no_open):
    """Fetch one file into the download folder (shared manifest and version backups), then open it."""
    import refresh_materials as refresh
    root = destination()
    manifest_path = root / '_sync/manifest.json'
    manifest = json.loads(manifest_path.read_text(encoding='utf-8')) if manifest_path.exists() else {}
    out('Downloading ' + item['name'] + ' ...')
    result = refresh.transfer(item, manifest.get(item['key']), root)
    manifest[item['key']] = result
    refresh.save_json(manifest_path, manifest)
    path = root / item['path']
    out(result['status'] + ': ' + str(path))
    if not no_open:
        os.startfile(str(path)) if hasattr(os, 'startfile') else out('Open it from: ' + str(path))


def cmd_login(args, api, out):
    username = args.username or input('UDEA login (student ID): ').strip()
    session = udea_api.login(username, getpass.getpass('Password (hidden): '))
    out('Signed in as ' + session['username'] + ' (now the active account). Only the session token was saved; your password was not.')
    out('Downloads for this account go to ' + str(destination()))


def cmd_logout(args, api, out):
    if args.all:
        gone = [udea_api.clear_session(account=a) for a in udea_api.saved_accounts()]
        out('Signed out of %d account(s). Saved session tokens removed.' % len(gone))
        return
    account = udea_api.check_account(args.account) if args.account else udea_api.active_account()
    if not account or account not in udea_api.saved_accounts():
        raise ValueError('No saved login' + (' for ' + account if account else '') + '; see `udea accounts`.')
    udea_api.clear_session(account=account)
    now = udea_api.active_account()
    out('Signed out of ' + account + '. Its folder and term settings are kept for next time.' +
        ('\nActive account: ' + now if now else ''))


def account_rows(config=None):
    import udea_manager
    active = udea_api.active_account(config)
    return [{'account': a, 'active': a == active,
             'saved_at': (udea_api.read_session_file(udea_api.account_file(a)) or {}).get('saved_at'),
             'folder': udea_api.assign_destination(a, config),
             'term': udea_api.account_settings(a, config).get('term') or 'current'}
            for a in udea_api.saved_accounts(config)]


def cmd_accounts(args, api, out):
    found = account_rows()
    emit(args, out, 'local', found, lambda: views.table(['', 'Account', 'Signed in (UTC)', 'Folder'], [
        ('*' if a['active'] else '', a['account'], (a['saved_at'] or '')[:16].replace('T', ' '), a['folder']) for a in found])
        + '\n\n* active.  Switch with `udea switch ID`; run one command as another with `udea --account ID ...`.'
        if found else 'No saved accounts. Add one with `udea login`.')


def cmd_switch(args, api, out):
    account = udea_api.set_active(args.account)
    out('Active account: ' + account + '. Downloads go to ' + str(destination()))


def cmd_whoami(args, api, out):
    me = data.account(dashboard(api))
    emit(args, out, DASH, me, lambda: views.text(me['name']) + '  (' + views.text(me['student_id']) + ')  group ' + views.text(me['group']))


def cmd_today(args, api, out):
    d, now = dashboard(api), datetime.now(data.TZ)
    emit(args, out, DASH, data.week(d, data.DAYS[now.weekday()]), lambda: views.timetable(d, True, now), [WEEK_ONLY])


def dashboard_view(record, render, warnings=()):
    def run(args, api, out):
        d = dashboard(api)
        emit(args, out, DASH, record(d), lambda: render(d), warnings)
    return run


def cmd_lessons(args, api, out):
    items = module_items(api, views.pick_module(dashboard(api), args.module))
    record = [{'number': i, 'folder': x['folder'], 'name': x['name'], 'size': x.get('listed_size')} for i, x in enumerate(items, 1)]
    emit(args, out, 'lesson/all + cclsmodule', record, lambda: views.files(items))


def cmd_get(args, api, out):
    module = views.pick_module(dashboard(api), args.module)
    items = module_items(api, module)
    if not 1 <= args.file <= len(items):
        raise ValueError('File number out of range; see `udea lessons ' + str(args.module) + '`.')
    download(items[args.file - 1], out, args.no_open)


def cmd_assessments(args, api, out):
    module = views.pick_module(dashboard(api), args.module)
    emit(args, out, DASH, data.assessments(module), lambda: views.assessments(module), [NOT_DEADLINES])


def cmd_calendar(args, api, out):
    found = data.events(api.get('calendar/event/student/'))
    now = datetime.now(data.TZ)
    try:
        year, month = (int(x) for x in args.month.split('-')) if args.month else (now.year, now.month)
        datetime(year, month, 1)
    except ValueError:
        raise ValueError('Use --month YYYY-MM, e.g. --month 2026-12') from None
    record = found if args.all else data.month_events(found, year, month)
    if args.all:
        render = lambda: views.table(['Start', 'End', 'Event', 'Type'], [(e['start'], e['end'], e['title'], e['type']) for e in found])
    else:
        render = lambda: views.calendar(found, year, month)
    emit(args, out, 'calendar/event/student/', record, render, ['All student calendar events are all-day; times are not given.'])


def cmd_library(args, api, out):
    found = data.books(api.get('e_library/all'))
    if not args.words and not args.category:
        counts = {}
        for b in found:
            counts[b['category']] = counts.get(b['category'], 0) + 1
        record = {'total_books': len(found), 'categories': [{'category': k, 'books': v} for k, v in sorted(counts.items(), key=lambda kv: -kv[1])]}
        emit(args, out, 'e_library/all', record, lambda: str(len(found)) + ' books. Search with `udea library WORDS`.\n\n' + views.categories(found))
        return
    matches = data.search_books(found, args.words, args.category)
    record = {'total_books': len(found), 'matches': len(matches), 'shown': matches[:args.limit]}
    emit(args, out, 'e_library/all', record, lambda: views.library(matches, len(found), args.limit))


def cmd_book(args, api, out):
    import refresh_materials as refresh
    raw = next((views.obj(b) for b in views.rows(views.obj(api.get('e_library/all')).get('files')) if views.obj(b).get('id') == args.id), None)
    if not raw:
        raise ValueError('No library book with id ' + str(args.id) + '; search with `udea library WORDS`.')
    attachment = views.obj(raw.get('attachment'))
    if not attachment.get('original_url'):
        raise ValueError('That book has no downloadable file.')
    category = refresh.safe(views.obj(raw.get('category')).get('title') or 'Other')
    name = refresh.safe(attachment.get('original_name') or (str(raw.get('title')) + '.' + str(raw.get('extension') or 'pdf')))
    item = {'key': 'library|' + str(raw['id']), 'module': 'Library', 'folder': category, 'name': name,
            'url': attachment['original_url'], 'listed_size': attachment.get('file_size'), 'path': 'Library/' + category + '/' + name}
    download(item, out, args.no_open)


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
    if args.values == ['clear']:
        udea_api.update_account_settings({'term': None}, path=config)
    elif len(args.values) == 2 and udea_api.valid_term(*args.values):
        udea_api.update_account_settings({'term': {'academic_year_id': args.values[0], 'semester': args.values[1]}}, path=config)
    elif args.values:
        raise ValueError('Use: udea term YEAR_ID SEMESTER   or   udea term clear')
    term = udea_api.term_params(config)
    current = 'academic year id ' + term['academic_year_id'] + ', semester ' + term['semester'] if term else 'current (LMS default)'
    if args.values:
        out('Term: ' + current)
        return
    api = udea_api.client()
    named = lambda x: x.get('name') or x.get('title') or x.get('semester_title') or x.get('short_name')
    lists = {key: [{'id': x.get('id'), 'name': named(x)} for x in map(views.obj, listing(api.get(path)))]
             for key, path in (('academic_years', 'academicyear/all'), ('semesters', 'semester/all'))}
    emit(args, out, 'academicyear/all + semester/all', dict(lists, selected=term or 'current'), lambda: 'Term: ' + current + ''.join(
        '\n\n' + title + '\n' + views.table(['Id', 'Name'], [(x['id'], x['name']) for x in lists[key]])
        for key, title in (('academic_years', 'Academic years'), ('semesters', 'Semesters'))))


def listing(found):
    """Rows from a list response or a common {data|results|items: [...]} wrapper."""
    if isinstance(found, dict):
        found = next((found[k] for k in ('data', 'results', 'items') if isinstance(found.get(k), list)), [])
    return found if isinstance(found, list) else []


COMMANDS = {
    'login': cmd_login, 'logout': cmd_logout, 'accounts': cmd_accounts, 'switch': cmd_switch,
    'whoami': cmd_whoami, 'today': cmd_today,
    'week': dashboard_view(data.week, views.timetable, [WEEK_ONLY]),
    'dates': dashboard_view(data.dates, views.dates, [NOT_DEADLINES]),
    'grades': dashboard_view(data.grades, views.grades),
    'results': dashboard_view(data.results, views.results, ['Average is credit-weighted over published overall marks only.']),
    'attendance': dashboard_view(data.attendance, views.attendance,
                                 ['Totals only: the LMS does not show students a class-by-class attendance history.']),
    'modules': dashboard_view(data.modules, views.modules),
    'lessons': cmd_lessons, 'get': cmd_get, 'assessments': cmd_assessments, 'submit': cmd_submit,
    'calendar': cmd_calendar, 'library': cmd_library, 'book': cmd_book, 'term': cmd_term, 'folder': cmd_folder,
}
OFFLINE = {'login', 'logout', 'accounts', 'switch', 'term', 'folder'}


def parser():
    p = argparse.ArgumentParser(prog='udea', description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest='command')
    as_json = argparse.ArgumentParser(add_help=False)
    as_json.add_argument('--json', action='store_true', help='print a JSON envelope instead of a table')
    read = lambda name: sub.add_parser(name, parents=[as_json])
    sub.add_parser('login').add_argument('username', nargs='?')
    lo = sub.add_parser('logout')
    lo.add_argument('account', nargs='?', help='account to sign out (default: the active one)')
    lo.add_argument('--all', action='store_true', help='sign out of every saved account')
    read('accounts')
    sub.add_parser('switch').add_argument('account')
    for name in ('whoami', 'today', 'week', 'dates', 'grades', 'results', 'attendance', 'modules'):
        read(name)
    read('lessons').add_argument('module')
    read('assessments').add_argument('module')
    c = read('calendar')
    c.add_argument('--month', help='YYYY-MM (default: this month)')
    c.add_argument('--all', action='store_true', help='every event, not one month')
    lib = read('library')
    lib.add_argument('words', nargs='*', help='words to match in title, author, category or type')
    lib.add_argument('--category', help='only this category (part of its name is enough)')
    lib.add_argument('--limit', type=int, default=25)
    b = sub.add_parser('book')
    b.add_argument('id', type=int)
    b.add_argument('--no-open', action='store_true', help='download only')
    g = sub.add_parser('get')
    g.add_argument('module')
    g.add_argument('file', type=int)
    g.add_argument('--no-open', action='store_true', help='download only')
    s = sub.add_parser('submit')
    s.add_argument('module')
    s.add_argument('assessment', type=int)
    s.add_argument('files', nargs='+')
    read('term').add_argument('values', nargs='*')
    f = sub.add_parser('folder')
    f.add_argument('path', nargs='?', help='absolute folder outside this repository')
    f.add_argument('--open', action='store_true', help='open it in Explorer')
    sub.add_parser('sync', add_help=False)
    sub.add_parser('export', add_help=False)
    return p


def split_account(argv):
    """Pull `--account ID` / `--account=ID` / `-a ID` out of argv, wherever it appears."""
    rest, account, i = [], None, 0
    while i < len(argv):
        arg = argv[i]
        if arg in ('--account', '-a'):
            if i + 1 >= len(argv):
                raise ValueError('--account needs an account id; see `udea accounts`.')
            account, i = argv[i + 1], i + 2
            continue
        if arg.startswith('--account='):
            account = arg.split('=', 1)[1]
        else:
            rest.append(arg)
        i += 1
    return rest, account


def main(argv=None, out=print):
    argv = sys.argv[1:] if argv is None else argv
    try:
        argv, account = split_account(argv)
        udea_api.use_account(account)
    except ValueError as e:
        print(str(e), file=sys.stderr)
        return 1
    try:
        return run_command(argv, out)
    finally:
        udea_api.use_account(None)


def run_command(argv, out):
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
    if not args.command:
        parser().print_help()
        return 0
    try:
        api = None if args.command in OFFLINE else udea_api.client()
        COMMANDS[args.command](args, api, out)
        return 0
    except KeyboardInterrupt:
        return 130
    except (RuntimeError, ValueError, OSError) as e:
        if getattr(args, 'json', False):
            out(json.dumps({'error': str(e), 'data': None}, ensure_ascii=False))
        else:
            print(str(e), file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
