"""Plain records extracted from LMS replies. Shared by the console tables and `--json` output.

Pure functions, no network. Records never include material URLs, file tokens or contact details.
"""
from datetime import datetime, timedelta, timezone

TZ = timezone(timedelta(hours=5), 'Asia/Tashkent')
DAYS = ('monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday')


def obj(value):
    return value if isinstance(value, dict) else {}


def rows(value):
    return value if isinstance(value, list) else []


def clean(value):
    """Scalar or None; collapses whitespace runs the LMS sometimes leaves in names."""
    if isinstance(value, str):
        return ' '.join(value.split()) or None
    return value if type(value) in (int, float, bool) else None


def local(ms):
    """Unix milliseconds -> Tashkent datetime, or None for anything implausible."""
    if type(ms) in (int, float) and 946684800000 <= ms <= 4102444800000:
        return datetime.fromtimestamp(ms / 1000, TZ)
    return None


def iso(ms):
    dt = local(ms)
    return dt.isoformat() if dt else None


def number(value):
    """'68', '68%', 68 -> 68.0; 'TBA' and friends -> None."""
    try:
        return float(str(value).strip().rstrip('%')) if value not in (None, '', True, False) else None
    except ValueError:
        return None


def code(m):
    return clean(obj(obj(m).get('module')).get('code'))


def title(m):
    return clean(obj(obj(m).get('module')).get('title') or obj(m).get('title'))


def account(d):
    a = obj(obj(d).get('account_info'))
    name = ' '.join(x for x in (clean(a.get('firstname')), clean(a.get('lastname'))) if x)
    return {'name': name or None, 'student_id': clean(a.get('username')), 'group': clean(obj(a.get('group')).get('title'))}


def classes(d, day=None):
    t = obj(obj(d).get('timetable'))
    out = []
    for name in DAYS if day is None else (day,):
        for c in map(obj, rows(t.get(name))):
            p = obj(c.get('period'))
            out.append({'day': name, 'start': clean(p.get('starttime')), 'end': clean(p.get('endtime')),
                        'module': clean(obj(c.get('subject')).get('name')), 'room': clean(obj(c.get('classroom')).get('name')),
                        'teacher': clean(obj(c.get('teacher')).get('teacherName')), 'status': clean(obj(c.get('status')).get('label')),
                        'date': iso(c.get('timetable_date'))})
    return out


def week(d, day=None):
    t = obj(obj(d).get('timetable'))
    return {'week_start': iso(t.get('tw_start_date')), 'week_end': iso(t.get('tw_end_date')), 'day': day, 'classes': classes(d, day)}


def upcoming(d):
    found = sorted(map(obj, rows(obj(d).get('upcoming_deadlines'))), key=lambda x: x.get('date') if type(x.get('date')) in (int, float) else 0)
    return [{'when': iso(x.get('date')), 'module_code': clean(x.get('code')), 'title': clean(x.get('title')), 'type': clean(x.get('type'))}
            for x in found]


def assessments(m):
    return [{'number': i, 'id': a.get('id'), 'module_code': code(m), 'assessment': clean(obj(a.get('component_type')).get('label')),
             'weight': clean(a.get('weight')), 'starts': iso(a.get('start_date')), 'dates_text': clean(a.get('dates_text')),
             'upload_box': bool(a.get('has_drop_zone') or a.get('has_secondary_drop_zone')),
             'attempt': a.get('current_attempt'), 'mark': clean(a.get('mark')), 'mark_status': clean(a.get('mark_status'))}
            for i, a in enumerate(map(obj, rows(obj(m).get('assessment_criteria'))), 1)]


def dates(d):
    return {'upcoming': upcoming(d), 'assessments': [a for m in rows(obj(d).get('modules')) for a in assessments(m)]}


def modules(d):
    return [{'number': i, 'code': code(m), 'title': title(m), 'credits': obj(m).get('credit'),
             'teachers': clean(obj(m).get('module_teachers_str')), 'overall_mark': clean(obj(m).get('overall_mark'))}
            for i, m in enumerate(rows(obj(d).get('modules')), 1)]


def grades(d):
    return [dict(m, assessments=assessments(raw)) for m, raw in zip(modules(d), rows(obj(d).get('modules')))]


def attendance(d):
    return [{'module': clean(obj(a).get('module_name')), 'absent_hours': obj(a).get('absent_hours')}
            for a in rows(obj(d).get('attendance_info'))]


def results(d):
    """Credits and overall marks per module; the average is credit-weighted over published marks only."""
    found = modules(d)
    marked = [(number(m['overall_mark']), number(m['credits'])) for m in found]
    marked = [(mark, credits) for mark, credits in marked if mark is not None and credits]
    total = sum(number(m['credits']) or 0 for m in found)
    weighted = sum(credits for _, credits in marked)
    return {'modules': [{k: m[k] for k in ('number', 'code', 'title', 'credits', 'overall_mark')} for m in found],
            'credits_total': total, 'credits_with_mark': weighted,
            'weighted_average': round(sum(mark * credits for mark, credits in marked) / weighted, 1) if weighted else None}


def events(raw):
    """Calendar events sorted by start; all LMS student events are all-day."""
    out = []
    for e in map(obj, rows(raw)):
        start = local(e.get('start_date') if e.get('start_date') is not None else e.get('start'))
        if not start:
            continue
        end = local(e.get('end_date') if e.get('end_date') is not None else e.get('end'))
        out.append({'title': clean(e.get('title')), 'type': clean(e.get('type')), 'start': start.date().isoformat(),
                    'end': end.date().isoformat() if end else None, 'description': clean(e.get('description'))})
    return sorted(out, key=lambda e: (e['start'], e['title'] or ''))


def month_events(found, year, month):
    """Events overlapping the given month."""
    first = '%04d-%02d-01' % (year, month)
    last = '%04d-%02d-31' % (year, month)
    return [e for e in found if e['start'] <= last and (e['end'] or e['start']) >= first]


def books(raw):
    return [{'id': b.get('id'), 'title': clean(b.get('title')), 'author': clean(b.get('author')),
             'year': b.get('published_year'), 'category': clean(obj(b.get('category')).get('title')),
             'type': clean(b.get('file_type')), 'language': clean(b.get('language_type')),
             'extension': clean(b.get('extension') or obj(b.get('attachment')).get('extension')),
             'size': obj(b.get('attachment')).get('file_size') or b.get('size')}
            for b in map(obj, rows(obj(raw).get('files')))]


def search_books(found, words=(), category=None):
    words = [w.casefold() for w in words]
    def hit(b):
        hay = ' '.join(str(b.get(k) or '') for k in ('title', 'author', 'category', 'type')).casefold()
        return all(w in hay for w in words) and (not category or category.casefold() in (b['category'] or '').casefold())
    return [b for b in found if hit(b)]
