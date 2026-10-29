"""Browser-free client, views and `udea` commands. Synthetic data; no network or real credentials."""
from datetime import datetime
from io import BytesIO
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
from urllib.error import HTTPError

sys.path.insert(0, str(Path(__file__).parents[1] / 'scripts'))
import os as _os, tempfile as _tempfile; _os.environ['LOCALAPPDATA'] = _tempfile.mkdtemp(prefix='udea-test-')  # never touch real sessions
import udea_api
import udea_views as views


class Response(BytesIO):
    headers = {}

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False


def reply(data):
    return Response(json.dumps(data).encode('utf-8'))


def http_error(code, body=b'{"message": "Synthetic reason"}'):
    return HTTPError('https://api.edulab.app/x', code, 'error', {}, BytesIO(body))


DASHBOARD = {
    'account_info': {'username': 'SYN-1', 'firstname': 'Zoe', 'lastname': 'Synthetic', 'group': {'title': 'G1'}},
    'modules': [
        {'id': 11, 'title': 'Programming', 'credit': 20, 'overall_mark': 68, 'module': {'code': 'PRG101', 'title': 'Programming'},
         'assessment_criteria': [{'component_type': {'label': 'Coursework'}, 'weight': 40, 'mark': 72, 'mark_status': 'Published',
                                  'start_date': 1767225600000}]},
        {'id': 12, 'title': 'Maths', 'module': {'code': 'MTH101', 'title': 'Maths'}, 'assessment_criteria': []}],
    'timetable': {'tw_start_date': 1766966400000, 'tw_end_date': 1767484800000,
                  'thursday': [{'period': {'starttime': '09:00', 'endtime': '10:30'}, 'subject': {'name': 'Programming'},
                                'classroom': {'name': 'R204'}, 'teacher': {'teacherName': 'T. Synthetic'}}]},
    'upcoming_deadlines': [{'code': 'PRG101', 'title': 'CW1', 'type': 'Coursework', 'date': 1767225600000}],
    'attendance_info': [{'module_name': 'Programming', 'absent_hours': 2}]}


class ClientTests(unittest.TestCase):
    def test_login_sends_credentials_once_and_saves_only_token(self):
        seen = []
        def opener(request, timeout):
            seen.append(request)
            return reply({'token': 'synthetic-token', 'user_info': {'id': 1}})
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'session.json'
            session = udea_api.login('SYN-1', 'secret-pass', opener=opener, path=path)
            self.assertEqual(session['token'], 'synthetic-token')
            self.assertEqual(seen[0].full_url, 'https://api.edulab.app/edulab_udea/api/v1/signin')
            self.assertEqual(json.loads(seen[0].data), {'username': 'SYN-1', 'password': 'secret-pass', 'type': 'ID'})
            self.assertEqual(seen[0].get_header('Institution'), '2')
            saved = path.read_text(encoding='utf-8')
            self.assertNotIn('secret-pass', saved)
            self.assertEqual(udea_api.load_session(path)['token'], 'synthetic-token')

    def test_login_failures_never_save_or_echo_password(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'session.json'
            def rejected(request, timeout):
                raise http_error(400)
            with self.assertRaisesRegex(RuntimeError, 'Synthetic reason') as caught:
                udea_api.login('SYN-1', 'secret-pass', opener=rejected, path=path)
            self.assertNotIn('secret-pass', str(caught.exception))
            with self.assertRaisesRegex(RuntimeError, 'did not return a session token'):
                udea_api.login('SYN-1', 'secret-pass', opener=lambda r, timeout: reply({'ok': True}), path=path)
            with self.assertRaises(ValueError):
                udea_api.login('', 'x', path=path)
            self.assertFalse(path.exists())

    def test_email_login_type_and_selected_institution(self):
        seen = []
        def opener(request, timeout):
            seen.append(request)
            return reply({'token': 't', 'user_info': {'selected_institution': {'id': 5}}})
        with tempfile.TemporaryDirectory() as tmp:
            session = udea_api.login('syn@example.invalid', 'p', opener=opener, path=Path(tmp) / 's.json')
        self.assertEqual(json.loads(seen[0].data)['type'], 'EMAIL')
        self.assertEqual(session['institution'], '5')
        for info in ({}, {'user_info': {'selected_institution': 'x'}}, {'user_info': None}):
            self.assertIsNone(udea_api.selected_institution(info))

    def test_nested_token_shapes(self):
        self.assertEqual(udea_api.find_token({'data': {'access_token': 'a'}}), 'a')
        self.assertIsNone(udea_api.find_token({'data': {'token': ''}}))

    def test_requests_carry_auth_and_expired_session_is_removed(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'session.json'
            udea_api.write_private(path, {'token': 'tok', 'institution': '2'})
            seen = []
            api = udea_api.client(opener=lambda r, timeout: seen.append(r) or reply({'ok': 1}), path=path)
            self.assertEqual(api.get('lesson/all', {'ccls_module_id': 5, 'skip': None}), {'ok': 1})
            self.assertEqual(seen[0].full_url, udea_api.API + 'lesson/all?ccls_module_id=5')
            self.assertEqual(seen[0].get_header('Authorization'), 'Bearer tok')
            def expired(request, timeout):
                raise http_error(401)
            with self.assertRaises(udea_api.SessionExpired):
                udea_api.Client(udea_api.load_session(path), expired, path).get('dashboard/v2/student')
            self.assertFalse(path.exists())
            with self.assertRaises(udea_api.NotSignedIn):
                udea_api.client(path=path)

    def test_refuses_other_hosts(self):
        for url in ('https://evil.invalid/x', 'http://api.edulab.app/x'):
            with self.assertRaises(ValueError):
                udea_api.url_for(url)

    def test_upload_is_multipart_with_files_field(self):
        with tempfile.TemporaryDirectory() as tmp:
            file = Path(tmp) / 'report.pdf'
            file.write_bytes(b'%PDF-synthetic')
            seen = []
            api = udea_api.Client({'token': 't'}, lambda r, timeout: seen.append(r) or reply([{'id': 9}]))
            self.assertEqual(api.upload('media/upload/react', [file]), [{'id': 9}])
            body = seen[0].data
            self.assertIn(b'name="files"; filename="report.pdf"', body)
            self.assertIn(b'%PDF-synthetic', body)
            self.assertIn('multipart/form-data; boundary=', seen[0].get_header('Content-type'))

    def test_term_params_validates_saved_term(self):
        with tempfile.TemporaryDirectory() as tmp:
            config = Path(tmp) / 'config.json'
            self.assertEqual(udea_api.term_params(config), {})
            config.write_text(json.dumps({'term': {'academic_year_id': '7', 'semester': 2}}), encoding='utf-8')
            self.assertEqual(udea_api.term_params(config), {'academic_year_id': '7', 'semester': '2'})
            config.write_text(json.dumps({'term': {'academic_year_id': '7', 'semester': -1}}), encoding='utf-8')
            self.assertEqual(udea_api.term_params(config), {'academic_year_id': '7', 'semester': '-1'})
            for bad in ({'academic_year_id': '7&x=1', 'semester': 2}, {'academic_year_id': '-7', 'semester': 1},
                        {'academic_year_id': '7', 'semester': '--1'}, {'academic_year_id': '7'}):
                config.write_text(json.dumps({'term': bad}), encoding='utf-8')
                self.assertEqual(udea_api.term_params(config), {})


class ViewTests(unittest.TestCase):
    def test_timetable_today_and_week(self):
        thursday = datetime(2026, 1, 1, 8, 0, tzinfo=views.TZ)
        today = views.timetable(DASHBOARD, today_only=True, now=thursday)
        self.assertIn('09:00-10:30', today)
        self.assertIn('R204', today)
        friday = datetime(2026, 1, 2, 8, 0, tzinfo=views.TZ)
        self.assertIn('No classes listed for today', views.timetable(DASHBOARD, today_only=True, now=friday))
        self.assertIn('Week 29 Dec - 04 Jan 2026', views.timetable(DASHBOARD))
        self.assertIn('No classes', views.timetable({}))

    def test_grades_dates_attendance_modules(self):
        grades = views.grades(DASHBOARD)
        self.assertIn('PRG101  Programming    overall: 68', grades)
        self.assertIn('72', grades)
        self.assertIn('MTH101  Maths    overall: not published', grades)
        self.assertIn('Thu 01 Jan 05:00', views.dates(DASHBOARD))
        self.assertIn('2', views.attendance(DASHBOARD))
        self.assertIn('PRG101  Programming', views.modules(DASHBOARD))
        for empty in (views.grades({}), views.attendance({}), views.modules({})):
            self.assertTrue(empty.startswith('No '))

    def test_pick_module_by_number_or_unique_text(self):
        self.assertEqual(views.pick_module(DASHBOARD, '2')['id'], 12)
        self.assertEqual(views.pick_module(DASHBOARD, 'prg')['id'], 11)
        for bad in ('0', '3', 'zzz', '101'):
            with self.assertRaises(ValueError):
                views.pick_module(DASHBOARD, bad)


class FakeApi:
    def __init__(self):
        self.calls = []

    def get(self, path, params=None):
        self.calls.append(path)
        if path == 'dashboard/v2/student':
            return DASHBOARD
        if path == 'lesson/all':
            return [{'name': 'Week 1', 'priority': 1, 'materials': [
                {'id': 5, 'original_name': 'slides.pdf', 'original_url': 'https://api.edulab.app/f/slides.pdf', 'file_size': 2048}]}]
        return {}


class CommandTests(unittest.TestCase):
    def run_udea(self, *argv):
        import udea
        out, api = [], FakeApi()
        with patch.object(udea.udea_api, 'client', return_value=api), \
             patch.object(udea.udea_api, 'term_params', return_value={}):
            code = udea.main(list(argv), out=out.append)
        return code, '\n'.join(out), api

    def test_read_commands(self):
        code, text, _ = self.run_udea('grades')
        self.assertEqual(code, 0)
        self.assertIn('overall: 68', text)
        code, text, api = self.run_udea('lessons', 'PRG')
        self.assertIn('01 Week 1', text)
        self.assertIn('  1  slides.pdf (2.0 KB)', text)
        self.assertIn('cclsmodule/11', api.calls)
        self.assertIn('SYN-1', self.run_udea('whoami')[1])

    def test_get_downloads_into_destination_without_opening_when_asked(self):
        import udea
        with tempfile.TemporaryDirectory() as tmp:
            with patch.object(udea, 'destination', return_value=Path(tmp)), \
                 patch('refresh_materials.urlopen', return_value=Response(b'pdf-bytes')), \
                 patch.object(udea.os, 'startfile', create=True) as opener:
                code, text, _ = self.run_udea('get', '1', '1', '--no-open')
            self.assertEqual(code, 0, text)
            opener.assert_not_called()
            self.assertEqual((Path(tmp) / 'Programming/01 Week 1/slides.pdf').read_bytes(), b'pdf-bytes')
            manifest = json.loads((Path(tmp) / '_sync/manifest.json').read_text(encoding='utf-8'))
            self.assertEqual(len(manifest), 1)

    def test_errors_return_nonzero(self):
        import udea
        self.assertEqual(self.run_udea('get', '1', '9')[0], 1)
        self.assertEqual(self.run_udea('lessons', 'zzz')[0], 1)
        with patch.object(udea.udea_api, 'client', side_effect=udea_api.NotSignedIn('Not signed in.')):
            self.assertEqual(udea.main(['today'], out=lambda _: None), 1)

    def test_term_set_and_clear_are_local(self):
        import udea
        import udea_manager
        with tempfile.TemporaryDirectory() as tmp:
            config = Path(tmp) / 'config.json'
            out = []
            with patch.object(udea_manager, 'default_config', return_value=config), \
                 patch.object(udea.udea_api, 'client', side_effect=AssertionError('network')):
                self.assertEqual(udea.main(['term', '7', '2'], out=out.append), 0)
                self.assertEqual(udea_api.term_params(config), {'academic_year_id': '7', 'semester': '2'})
                self.assertEqual(udea.main(['term', 'clear'], out=out.append), 0)
                self.assertEqual(udea_api.term_params(config), {})
                self.assertEqual(udea.main(['term', 'x'], out=out.append), 1)

    def test_folder_choose_keeps_term_and_refuses_repository(self):
        import udea
        import udea_manager
        with tempfile.TemporaryDirectory() as tmp:
            config = Path(tmp) / 'config.json'
            target = Path(tmp) / 'Downloads UDEA'
            out = []
            with patch.object(udea_manager, 'default_config', return_value=config), \
                 patch.object(udea.udea_api, 'client', side_effect=AssertionError('network')):
                self.assertEqual(udea.main(['term', '7', '2'], out=out.append), 0)
                self.assertEqual(udea.main(['folder', str(target)], out=out.append), 0)
                self.assertEqual(udea.main(['folder'], out=out.append), 0)
                self.assertIn('Downloads go to ' + str(target.resolve()), out[-1])
                self.assertEqual(udea_api.term_params(config), {'academic_year_id': '7', 'semester': '2'})
                repo = str(Path(udea.__file__).resolve().parents[1] / 'materials')
                for bad in (repo, 'relative/folder'):
                    self.assertEqual(udea.main(['folder', bad], out=out.append), 1)
                self.assertEqual(udea_manager.read_json(config, {})['destination'], str(target.resolve()))


class SubmitApi(FakeApi):
    def __init__(self, upload_reply=None, open_zone=True):
        super().__init__()
        self.upload_reply, self.open_zone, self.sent = upload_reply, open_zone, []

    def get(self, path, params=None):
        data = super().get(path, params)
        if path == 'dashboard/v2/student':
            data = json.loads(json.dumps(data))
            a = data['modules'][0]['assessment_criteria'][0]
            a.update(id=77, current_attempt=1, has_drop_zone=self.open_zone)
        return data

    def upload(self, path, files):
        self.sent.append(('upload', path, [Path(f).name for f in files]))
        return self.upload_reply if self.upload_reply is not None else [{'src': 'https://api.edulab.app/u/' + Path(f).name} for f in files]

    def post(self, path, payload=None):
        self.sent.append(('post', path, payload))
        return {'message': 'Saved'}


class SubmitTests(unittest.TestCase):
    def submit(self, api, answer='yes', files=None):
        import udea
        out = []
        with tempfile.TemporaryDirectory() as tmp:
            report = Path(tmp) / 'report.pdf'
            report.write_bytes(b'%PDF-synthetic')
            with patch.object(udea.udea_api, 'client', return_value=api), \
                 patch.object(udea.udea_api, 'term_params', return_value={}), \
                 patch('builtins.input', return_value=answer) as asked:
                code = udea.main(['submit', 'PRG', '1', *(files or [str(report)])], out=out.append)
        return code, '\n'.join(out), asked

    def test_confirmed_submit_uploads_then_registers_attempt(self):
        api = SubmitApi()
        code, text, _ = self.submit(api)
        self.assertEqual(code, 0, text)
        self.assertEqual(api.sent, [
            ('upload', 'media/upload/react', ['report.pdf']),
            ('post', 'assessment/homework', {'attempt': 1, 'criteria_id': 77, 'files': ['https://api.edulab.app/u/report.pdf']})])
        self.assertIn('About to SUBMIT', text)
        self.assertIn('Coursework', text)
        self.assertIn('LMS says: Saved', text)

    def test_anything_but_yes_sends_nothing(self):
        for answer in ('', 'y', 'no'):
            api = SubmitApi()
            code, text, _ = self.submit(api, answer)
            self.assertEqual(code, 0)
            self.assertEqual(api.sent, [])
            self.assertIn('Not submitted', text)

    def test_closed_zone_missing_file_and_bad_upload_reply(self):
        api = SubmitApi(open_zone=False)
        code, _, asked = self.submit(api)
        self.assertEqual((code, api.sent), (1, []))
        asked.assert_not_called()
        api = SubmitApi()
        self.assertEqual(self.submit(api, files=['Z:/definitely/missing.pdf'])[0], 1)
        self.assertEqual(api.sent, [])
        for reply in ([], [{'name': 'x'}], {'data': [{'src': ''}]}, 'text'):
            api = SubmitApi(upload_reply=reply)
            self.assertEqual(self.submit(api)[0], 1)
            self.assertEqual([s[0] for s in api.sent], ['upload'], 'must stop before registering the submission')

    def test_upload_reply_shapes(self):
        self.assertEqual(udea_api.uploaded_sources({'data': [{'src': 'a'}]}, 1), ['a'])
        self.assertEqual(udea_api.uploaded_sources({'src': 'a'}, 1), ['a'])
        with self.assertRaises(RuntimeError):
            udea_api.uploaded_sources([{'src': 'a'}], 2)

    def test_assessments_view(self):
        text = views.assessments(SubmitApi().get('dashboard/v2/student')['modules'][0])
        self.assertIn('Coursework', text)
        self.assertIn('Upload box', text)
        self.assertIn('yes', text)
        self.assertIn('No assessments listed', views.assessments(DASHBOARD['modules'][1]))


EVENTS = [
    {'title': 'Teaching week 8', 'type': 'TEACHING_WEEK', 'start_date': 1762714800000, 'end_date': 1763146800000},
    {'title': 'Exam (Programming)', 'type': 'ASSESSMENT_WEEK', 'start_date': 1762110000000, 'end_date': None},
    {'title': 'Bad', 'type': 'DEADLINE', 'start_date': 'nope'}]
LIBRARY = {'files': [
    {'id': 1, 'title': 'Python for Data Analysis', 'author': 'W. McKinney', 'published_year': 2022, 'category': {'title': 'Digital technology'},
     'file_type': 'TEXTBOOK', 'attachment': {'original_name': 'py.pdf', 'original_url': 'https://api.edulab.app/f/py.pdf', 'file_size': 2048,
                                             'jwt': 'SECRET-JWT'}},
    {'id': 2, 'title': 'War and Peace', 'author': 'L. Tolstoy', 'published_year': 1869, 'category': {'title': 'Belles lettres'},
     'file_type': 'ARTISTIC_LITERATURE', 'attachment': {}}]}


class DataApi(FakeApi):
    def get(self, path, params=None):
        if path not in ('calendar/event/student/', 'e_library/all'):
            return super().get(path, params)
        self.calls.append(path)
        return EVENTS if path == 'calendar/event/student/' else LIBRARY


class JsonAndNewScreenTests(unittest.TestCase):
    def run_udea(self, *argv):
        import udea
        out, api = [], DataApi()
        with patch.object(udea.udea_api, 'client', return_value=api), \
             patch.object(udea.udea_api, 'term_params', return_value={}):
            code = udea.main(list(argv), out=out.append)
        return code, '\n'.join(out), api

    def test_json_envelope_and_only_needed_request(self):
        code, text, api = self.run_udea('attendance', '--json')
        self.assertEqual(code, 0)
        reply = json.loads(text)
        self.assertEqual(set(reply), {'fetched_at', 'source', 'term', 'data', 'warnings'})
        self.assertEqual(reply['data'], [{'module': 'Programming', 'absent_hours': 2}])
        self.assertEqual(api.calls, ['dashboard/v2/student'], 'attendance must fetch nothing else')
        reply = json.loads(self.run_udea('grades', '--json')[1])
        self.assertEqual(reply['data'][0]['assessments'][0]['mark'], 72)
        week = json.loads(self.run_udea('week', '--json')[1])['data']
        self.assertEqual(week['classes'][0]['room'], 'R204')
        self.assertTrue(week['week_start'].startswith('2025-12-29'))

    def test_json_errors_are_json(self):
        import udea
        out = []
        with patch.object(udea.udea_api, 'client', side_effect=udea_api.NotSignedIn('Not signed in.')):
            self.assertEqual(udea.main(['today', '--json'], out=out.append), 1)
        self.assertEqual(json.loads(out[0]), {'error': 'Not signed in.', 'data': None})

    def test_results_weighted_average(self):
        code, text, _ = self.run_udea('results')
        self.assertIn('Credits: 20 in total, 20 with a published mark', text)
        self.assertIn('68.0%', text)
        import udea_data
        self.assertEqual(udea_data.number('68%'), 68.0)
        self.assertIsNone(udea_data.number('TBA'))
        self.assertIsNone(udea_data.results({'modules': [{'credit': 10, 'overall_mark': 'TBA'}]})['weighted_average'])

    def test_calendar_month_grid_and_events(self):
        code, text, api = self.run_udea('calendar', '--month', '2025-11')
        self.assertEqual(code, 0, text)
        self.assertIn('November 2025', text)
        self.assertIn(' 3*', text)
        self.assertIn('Teaching week 8', text)
        self.assertIn('Exam (Programming)', text)
        self.assertNotIn('Bad', text)
        self.assertEqual(api.calls, ['calendar/event/student/'])
        reply = json.loads(self.run_udea('calendar', '--all', '--json')[1])
        self.assertEqual([e['title'] for e in reply['data']], ['Exam (Programming)', 'Teaching week 8'])
        self.assertEqual(self.run_udea('calendar', '--month', '2025-13')[0], 1)

    def test_library_search_categories_and_no_tokens(self):
        text = self.run_udea('library', 'python')[1]
        self.assertIn('Python for Data Analysis', text)
        self.assertNotIn('War and Peace', text)
        self.assertIn('Belles lettres', self.run_udea('library')[1])
        reply = json.loads(self.run_udea('library', '--category', 'belles', '--json')[1])
        self.assertEqual([b['id'] for b in reply['data']['shown']], [2])
        self.assertNotIn('SECRET-JWT', self.run_udea('library', 'python', '--json')[1])
        self.assertNotIn('api.edulab.app', self.run_udea('library', 'python', '--json')[1])

    def test_book_download_and_missing_file(self):
        import udea
        with tempfile.TemporaryDirectory() as tmp:
            with patch.object(udea, 'destination', return_value=Path(tmp)), \
                 patch('refresh_materials.urlopen', return_value=Response(b'pdf')):
                code, text, _ = self.run_udea('book', '1', '--no-open')
            self.assertEqual(code, 0, text)
            self.assertEqual((Path(tmp) / 'Library/Digital technology/py.pdf').read_bytes(), b'pdf')
        self.assertEqual(self.run_udea('book', '2', '--no-open')[0], 1)
        self.assertEqual(self.run_udea('book', '99', '--no-open')[0], 1)


class AccountTests(unittest.TestCase):
    def setUp(self):
        import os
        self.tmp = tempfile.TemporaryDirectory()
        home = Path(self.tmp.name) / 'home'
        self.env = patch.dict(os.environ, {'LOCALAPPDATA': self.tmp.name, 'USERPROFILE': str(home), 'HOME': str(home)})
        self.env.start()

    def tearDown(self):
        udea_api.use_account(None)
        self.env.stop()
        self.tmp.cleanup()

    def sign_in(self, username, lms_username=None):
        reply = {'token': 'tok-' + username, 'user_info': {'username': lms_username} if lms_username else {}}
        return udea_api.login(username, 'secret-pass', opener=lambda request, timeout: Response(json.dumps(reply).encode()))

    def test_two_accounts_get_own_sessions_folders_and_terms(self):
        self.sign_in('SYN-1')
        self.sign_in('SYN-2')
        self.assertEqual(udea_api.saved_accounts(), ['SYN-1', 'SYN-2'])
        self.assertEqual(udea_api.active_account(), 'SYN-2', 'latest login becomes active')
        first, second = (udea_api.account_settings(a)['destination'] for a in ('SYN-1', 'SYN-2'))
        self.assertEqual(first, str(udea_api.default_destination()))
        self.assertEqual(second, str(udea_api.default_destination('SYN-2')))
        udea_api.update_account_settings({'term': {'academic_year_id': '7', 'semester': '2'}})
        self.assertEqual(udea_api.term_params(), {'academic_year_id': '7', 'semester': '2'})
        udea_api.set_active('SYN-1')
        self.assertEqual(udea_api.term_params(), {}, 'terms are per account')
        self.assertEqual(udea_api.client().session['token'], 'tok-SYN-1')
        stored = ''.join(p.read_text(encoding='utf-8') for p in Path(self.tmp.name).rglob('*.json'))
        self.assertNotIn('secret-pass', stored)

    def test_relogin_keeps_folder_and_lms_username_is_the_id(self):
        self.sign_in('syn@example.invalid', lms_username='SYN-9')
        self.assertEqual(udea_api.saved_accounts(), ['SYN-9'])
        udea_api.update_account_settings({'destination': 'D:/Chosen'})
        self.sign_in('SYN-9')
        self.assertEqual(udea_api.account_settings()['destination'], 'D:/Chosen')

    def test_logout_switch_and_override(self):
        import udea
        self.sign_in('SYN-1')
        self.sign_in('SYN-2')
        out = []
        self.assertEqual(udea.main(['--account', 'SYN-1', 'accounts', '--json'], out=out.append), 0)
        rows = json.loads(out[-1])['data']
        self.assertEqual([r['account'] for r in rows if r['active']], ['SYN-1'])
        self.assertIsNone(udea_api.ACCOUNT, 'override lasts one command only')
        self.assertEqual(udea_api.active_account(), 'SYN-2')
        self.assertEqual(udea.main(['--account=NOPE', 'today'], out=out.append), 1)
        self.assertEqual(udea.main(['switch', 'NOPE'], out=out.append), 1)
        self.assertEqual(udea.main(['switch', 'SYN-1'], out=out.append), 0)
        self.assertEqual(udea_api.active_account(), 'SYN-1')
        self.assertEqual(udea.main(['logout'], out=out.append), 0)
        self.assertEqual(udea_api.saved_accounts(), ['SYN-2'])
        self.assertEqual(udea_api.active_account(), 'SYN-2', 'another saved account takes over')
        self.assertIn('SYN-1', udea_api.read_config()['accounts'], 'settings kept for next login')
        self.assertEqual(udea.main(['logout', '--all'], out=out.append), 0)
        self.assertEqual(udea_api.saved_accounts(), [])
        with self.assertRaises(udea_api.NotSignedIn):
            udea_api.client()

    def test_several_accounts_without_active_ask_to_choose(self):
        self.sign_in('SYN-1')
        self.sign_in('SYN-2')
        config = udea_api.read_config()
        config['active'] = None
        udea_api.write_config(config)
        with self.assertRaisesRegex(udea_api.NotSignedIn, 'udea switch'):
            udea_api.client()

    def test_legacy_single_session_is_migrated_with_its_settings(self):
        udea_api.write_private(udea_api.session_path(), {'token': 'old', 'username': 'SYN-OLD', 'institution': '2'})
        udea_api.write_config({'destination': 'D:/Old', 'term': {'academic_year_id': '7', 'semester': '1'}})
        self.assertEqual(udea_api.saved_accounts(), ['SYN-OLD'])
        self.assertFalse(udea_api.session_path().exists())
        self.assertEqual(udea_api.active_account(), 'SYN-OLD')
        self.assertEqual(Path(udea_api.account_settings()['destination']), Path('D:/Old'))
        self.assertEqual(udea_api.term_params(), {'academic_year_id': '7', 'semester': '1'})
        self.sign_in('SYN-NEW')
        self.assertEqual(udea_api.account_settings('SYN-NEW')['destination'], str(udea_api.default_destination('SYN-NEW')))

    def test_folder_holding_another_students_export_is_not_reused(self):
        base = udea_api.default_destination()
        snapshot = base / '_personal/snapshots/abc'
        snapshot.mkdir(parents=True)
        (snapshot / 'university.json').write_text(json.dumps({'profile': {'username': 4242}}), encoding='utf-8')
        (base / '_personal/latest.json').write_text(json.dumps({'snapshot': 'abc'}), encoding='utf-8')
        self.assertEqual(udea_api.folder_owner(base), '4242', 'numeric LMS ids count too')
        self.sign_in('SYN-OTHER')
        self.assertEqual(udea_api.account_settings()['destination'], str(udea_api.default_destination('SYN-OTHER')))
        self.sign_in('4242')
        self.assertEqual(udea_api.account_settings()['destination'], str(base), 'the owner gets their folder back')
        import udea_manager
        self.assertEqual(udea_manager.current_destination(), base.resolve())

    def test_bad_account_ids(self):
        for bad in ('', '../x', 'a/b', 'a b', '..', 'x' * 101):
            with self.assertRaises(ValueError):
                udea_api.check_account(bad)


if __name__ == '__main__':
    unittest.main()
