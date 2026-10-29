"""Plain-text views of LMS data for the `udea` console commands. Pure functions, no network."""
import calendar as cal
from datetime import datetime

import udea_data as data
from udea_data import TZ, DAYS, obj, rows


def text(value, missing='-'):
    return missing if value is None or value == '' else str(value).replace('\n', ' ').strip()


def when(ms, fmt='%a %d %b %H:%M'):
    """Unix milliseconds -> Tashkent local time; anything else is unknown."""
    dt = data.local(ms)
    return dt.strftime(fmt) if dt else None


def short(iso_text, fmt='%a %d %b %H:%M'):
    return datetime.fromisoformat(iso_text).strftime(fmt) if iso_text else None


def table(headers, values):
    values = [[text(v) for v in row] for row in values]
    widths = [max(len(h), *(len(r[i]) for r in values)) if values else len(h) for i, h in enumerate(headers)]
    line = lambda cells: '  '.join(c.ljust(w) for c, w in zip(cells, widths)).rstrip()
    return '\n'.join([line(headers), line(['-' * w for w in widths]), *(line(r) for r in values)])


def module_label(m):
    return (text(data.code(m)) + '  ' if data.code(m) else '') + text(data.title(m))


def label(record):
    return (text(record['code']) + '  ' if record['code'] else '') + text(record['title'])


CLASS_HEADERS = ['Day', 'Time', 'Module', 'Room', 'Teacher', 'Status']


def class_rows(found):
    return [(c['day'].title()[:3], text(c['start']) + '-' + text(c['end']), c['module'], c['room'], c['teacher'], text(c['status'], ''))
            for c in found]


def timetable(dashboard, today_only=False, now=None):
    now = now or datetime.now(TZ)
    w = data.week(dashboard, DAYS[now.weekday()] if today_only else None)
    start, end = short(w['week_start'], '%d %b'), short(w['week_end'], '%d %b %Y')
    head = 'Week ' + (start + ' - ' + end if start and end else 'unknown')
    if today_only:
        head = 'Today, ' + now.strftime('%a %d %b') + ' (' + head + ')'
    if not w['classes']:
        return head + '\n\nNo classes listed ' + ('for today.' if today_only else 'this week.')
    return head + '\n\n' + table(CLASS_HEADERS, class_rows(w['classes']))


def dates(dashboard):
    d = data.dates(dashboard)
    out = ['Upcoming dates (LMS calendar dates; check the assessment brief for exact submission times)', '']
    out.append(table(['When', 'Module', 'Title', 'Type'], [(short(x['when']), x['module_code'], x['title'], x['type']) for x in d['upcoming']])
               if d['upcoming'] else 'No upcoming dates listed.')
    if d['assessments']:
        out += ['', 'Assessment schedule (start date is not necessarily a deadline)', '',
                table(['Starts', 'Module', 'Assessment', 'Weight %'], [
                    (short(a['starts']) or a['dates_text'], a['module_code'], a['assessment'], a['weight']) for a in d['assessments']])]
    return '\n'.join(out)


def grades(dashboard):
    out = []
    for m in data.grades(dashboard):
        out.append(label(m) + '    overall: ' + text(m['overall_mark'], 'not published'))
        marks = [(a['assessment'], a['weight'], a['mark'], a['mark_status']) for a in m['assessments']]
        out.append(table(['Assessment', 'Weight %', 'Mark', 'Status'], marks) if marks else '  (no assessments listed)')
        out.append('')
    return '\n'.join(out).rstrip() or 'No modules for this term.'


def attendance(dashboard):
    found = [(a['module'], a['absent_hours']) for a in data.attendance(dashboard)]
    return table(['Module', 'Absent hours'], found) if found else 'No attendance records listed.'


def modules(dashboard):
    found = [(m['number'], label(m), m['credits'], m['teachers']) for m in data.modules(dashboard)]
    return table(['#', 'Module', 'Credits', 'Teachers'], found) if found else 'No modules for this term.'


def results(dashboard):
    r = data.results(dashboard)
    if not r['modules']:
        return 'No modules for this term.'
    body = table(['Module', 'Credits', 'Overall mark'], [(label(m), m['credits'], text(m['overall_mark'], 'not published'))
                                                         for m in r['modules']])
    avg = '%.1f%%' % r['weighted_average'] if r['weighted_average'] is not None else 'none yet (no published marks)'
    return body + '\n\nCredits: %g in total, %g with a published mark\nCredit-weighted average: %s' % (
        r['credits_total'], r['credits_with_mark'], avg)


def pick_module(dashboard, query):
    """Module by 1-based number, or a unique case-insensitive match on code/title."""
    found = rows(obj(dashboard).get('modules'))
    query = str(query).strip()
    if query.isdigit():
        n = int(query)
        if 1 <= n <= len(found):
            return found[n - 1]
        raise ValueError('Module number out of range; see `udea modules`.')
    matches = [m for m in found if query.casefold() in module_label(m).casefold()]
    if len(matches) != 1:
        raise ValueError(('No module matches ' if not matches else 'Several modules match ') + repr(query) + '; use its number.')
    return matches[0]


def can_submit(a):
    a = obj(a)
    return bool(a.get('has_drop_zone') or a.get('has_secondary_drop_zone'))


def assessments(module):
    """Numbered assessments of one module, showing which accept uploads."""
    found = [(a['number'], a['assessment'], a['weight'], short(a['starts']) or a['dates_text'],
              'yes' if a['upload_box'] else 'no', a['attempt'], a['mark']) for a in data.assessments(module)]
    if not found:
        return module_label(module) + '\n\nNo assessments listed.'
    return module_label(module) + '\n\n' + table(['#', 'Assessment', 'Weight %', 'Date', 'Upload box', 'Attempt', 'Mark'], found)


def pick_assessment(module, number):
    found = rows(obj(module).get('assessment_criteria'))
    if not 1 <= number <= len(found):
        raise ValueError('Assessment number out of range; see `udea assessments`.')
    return obj(found[number - 1])


def calendar(found, year, month):
    """Month grid (Monday first): teaching weeks label their row, other events star their days and are listed below."""
    everything = data.month_events(found, year, month)
    weeks = [e for e in everything if e['type'] == 'TEACHING_WEEK']
    inside = [e for e in everything if e['type'] != 'TEACHING_WEEK']
    day_text = lambda d: '%04d-%02d-%02d' % (year, month, d)
    covers = lambda e, d: e['start'] <= day_text(d) <= (e['end'] or e['start'])
    marked = {d for e in inside for d in range(1, cal.monthrange(year, month)[1] + 1) if covers(e, d)}
    lines = [datetime(year, month, 1).strftime('%B %Y'), 'Mo  Tu  We  Th  Fr  Sa  Su']
    for wk in cal.monthcalendar(year, month):
        row = ' '.join(('%2d%s' % (d, '*' if d in marked else ' ')) if d else '   ' for d in wk)
        days = [d for d in wk if d]
        teaching = next((e['title'] for e in weeks if any(covers(e, d) for d in days)), None)
        lines.append((row + ('   ' + teaching if teaching else '')).rstrip())
    if not inside:
        return '\n'.join(lines) + '\n\nNo events this month.'
    span = lambda e: short(e['start'] + 'T00:00', '%a %d %b') + (' - ' + short(e['end'] + 'T00:00', '%a %d %b') if e['end'] and e['end'] != e['start'] else '')
    return '\n'.join(lines) + '\n\n' + table(['When', 'Event', 'Type'], [(span(e), e['title'], e['type']) for e in inside])


def library(found, total, limit):
    if not found:
        return 'No books match. Try fewer words, or `udea library` to see categories.'
    shown = found[:limit]
    body = table(['Id', 'Title', 'Author', 'Year', 'Category'], [
        (b['id'], (b['title'] or '')[:60], (b['author'] or '')[:30], b['year'], b['category']) for b in shown])
    more = '\n\nShowing %d of %d matches (library has %d). Use --limit or more words.' % (len(shown), len(found), total) if len(found) > len(shown) else ''
    return body + more + '\nDownload one with `udea book ID`.'


def categories(found):
    counts = {}
    for b in found:
        counts[b['category'] or '(none)'] = counts.get(b['category'] or '(none)', 0) + 1
    return table(['Category', 'Books'], sorted(counts.items(), key=lambda kv: -kv[1]))


def files(items):
    """Numbered material list for one module (items from refresh_materials.inventory)."""
    out, folder = [], None
    for i, x in enumerate(items, 1):
        if x['folder'] != folder:
            folder = x['folder']
            out += ['' if out else None, folder]
        size = x.get('listed_size')
        hint = ' (' + human(size) + ')' if isinstance(size, (int, float)) and size > 0 else ''
        out.append('  ' + str(i).rjust(3) + '  ' + x['name'] + hint)
    return '\n'.join(line for line in out if line is not None) or 'No materials listed.'


def human(n):
    for unit in ('B', 'KB', 'MB', 'GB'):
        if n < 1024 or unit == 'GB':
            return f'{n:.1f} {unit}' if unit != 'B' else f'{int(n)} B'
        n /= 1024
