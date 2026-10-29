"""Plain-text views of LMS data for the `udea` console commands. Pure functions, no network."""
from datetime import datetime, timedelta, timezone

TZ = timezone(timedelta(hours=5), 'Asia/Tashkent')
DAYS = ('monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday')


def obj(value):
    return value if isinstance(value, dict) else {}


def rows(value):
    return value if isinstance(value, list) else []


def text(value, missing='-'):
    return missing if value is None or value == '' else str(value).replace('\n', ' ').strip()


def when(ms, fmt='%a %d %b %H:%M'):
    """Unix milliseconds -> Tashkent local time; anything else is unknown."""
    if type(ms) in (int, float) and 946684800000 <= ms <= 4102444800000:
        return datetime.fromtimestamp(ms / 1000, TZ).strftime(fmt)
    return None


def table(headers, values):
    values = [[text(v) for v in row] for row in values]
    widths = [max(len(h), *(len(r[i]) for r in values)) if values else len(h) for i, h in enumerate(headers)]
    line = lambda cells: '  '.join(c.ljust(w) for c, w in zip(cells, widths)).rstrip()
    return '\n'.join([line(headers), line(['-' * w for w in widths]), *(line(r) for r in values)])


def module_label(m):
    m = obj(m)
    code = obj(m.get('module')).get('code')
    return (text(code) + '  ' if code else '') + text(obj(m.get('module')).get('title') or m.get('title'))


def classes(dashboard, day=None):
    t = obj(obj(dashboard).get('timetable'))
    out = []
    for name in DAYS if day is None else (day,):
        for c in rows(t.get(name)):
            c = obj(c)
            period = obj(c.get('period'))
            out.append((name.title()[:3], text(period.get('starttime')) + '-' + text(period.get('endtime')),
                        text(obj(c.get('subject')).get('name')), text(obj(c.get('classroom')).get('name')),
                        text(obj(c.get('teacher')).get('teacherName')), text(obj(c.get('status')).get('label'), '')))
    return out


def week_bounds(dashboard):
    t = obj(obj(dashboard).get('timetable'))
    return when(t.get('tw_start_date'), '%d %b'), when(t.get('tw_end_date'), '%d %b %Y')


def timetable(dashboard, today_only=False, now=None):
    now = now or datetime.now(TZ)
    start, end = week_bounds(dashboard)
    head = 'Week ' + (start + ' - ' + end if start and end else 'unknown')
    if today_only:
        day = DAYS[now.weekday()]
        found = classes(dashboard, day)
        title = 'Today, ' + now.strftime('%a %d %b') + ' (' + head + ')'
        if not found:
            return title + '\n\nNo classes listed for today.'
        return title + '\n\n' + table(['Day', 'Time', 'Module', 'Room', 'Teacher', 'Status'], found)
    found = classes(dashboard)
    if not found:
        return head + '\n\nNo classes listed this week.'
    return head + '\n\n' + table(['Day', 'Time', 'Module', 'Room', 'Teacher', 'Status'], found)


def dates(dashboard):
    d = obj(dashboard)
    upcoming = sorted(rows(d.get('upcoming_deadlines')), key=lambda x: obj(x).get('date') or 0)
    out = ['Upcoming dates (LMS calendar dates; check the assessment brief for exact submission times)', '']
    out.append(table(['When', 'Module', 'Title', 'Type'], [
        (when(obj(x).get('date')), obj(x).get('code'), obj(x).get('title'), obj(x).get('type')) for x in upcoming])
        if upcoming else 'No upcoming dates listed.')
    assessments = [(when(obj(a).get('start_date')) or obj(a).get('dates_text'), obj(obj(m).get('module')).get('code') or obj(m).get('title'),
                    obj(obj(a).get('component_type')).get('label'), obj(a).get('weight'))
                   for m in rows(d.get('modules')) for a in rows(obj(m).get('assessment_criteria'))]
    if assessments:
        out += ['', 'Assessment schedule (start date is not necessarily a deadline)', '',
                table(['Starts', 'Module', 'Assessment', 'Weight %'], assessments)]
    return '\n'.join(out)


def grades(dashboard):
    out = []
    for m in rows(obj(dashboard).get('modules')):
        m = obj(m)
        out.append(module_label(m) + '    overall: ' + text(m.get('overall_mark'), 'not published'))
        marks = [(obj(a.get('component_type')).get('label'), a.get('weight'), a.get('mark'), a.get('mark_status'))
                 for a in map(obj, rows(m.get('assessment_criteria')))]
        out.append(table(['Assessment', 'Weight %', 'Mark', 'Status'], marks) if marks else '  (no assessments listed)')
        out.append('')
    return '\n'.join(out).rstrip() or 'No modules for this term.'


def attendance(dashboard):
    found = [(obj(a).get('module_name'), obj(a).get('absent_hours')) for a in rows(obj(dashboard).get('attendance_info'))]
    return table(['Module', 'Absent hours'], found) if found else 'No attendance records listed.'


def modules(dashboard):
    found = [(i, module_label(m), obj(m).get('credit'), obj(m).get('module_teachers_str'))
             for i, m in enumerate(rows(obj(dashboard).get('modules')), 1)]
    return table(['#', 'Module', 'Credits', 'Teachers'], found) if found else 'No modules for this term.'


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
    found = [(i, obj(a.get('component_type')).get('label'), a.get('weight'), when(a.get('start_date')) or a.get('dates_text'),
              'yes' if can_submit(a) else 'no', a.get('current_attempt'), a.get('mark'))
             for i, a in enumerate(map(obj, rows(obj(module).get('assessment_criteria'))), 1)]
    if not found:
        return module_label(module) + '\n\nNo assessments listed.'
    return module_label(module) + '\n\n' + table(['#', 'Assessment', 'Weight %', 'Date', 'Upload box', 'Attempt', 'Mark'], found)


def pick_assessment(module, number):
    found = rows(obj(module).get('assessment_criteria'))
    if not 1 <= number <= len(found):
        raise ValueError('Assessment number out of range; see `udea assessments`.')
    return obj(found[number - 1])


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
