"""Browser-free UDEA (Edulab) API client. Stdlib only.

The password is sent once to /signin and never stored. Only the returned
session token is kept, in a per-user file outside the repository.
"""
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode, urlparse
from urllib.request import Request, urlopen
from datetime import datetime, timezone
import json
import mimetypes
import os
import tempfile
import uuid

API = 'https://api.edulab.app/edulab_udea/api/v1/'
HOST = 'api.edulab.app'
DEFAULT_INSTITUTION = '2'
AGENT = 'UDEA-Console/1.0'


class NotSignedIn(RuntimeError):
    """No saved session; run `udea login`."""


class SessionExpired(RuntimeError):
    """The LMS rejected the saved token; it has been removed."""


def state_dir():
    return Path(os.environ.get('LOCALAPPDATA', Path.home() / '.config')) / 'UDEA-Manager'


def session_path():
    return state_dir() / 'session.json'


def write_private(path, data):
    """Atomic write; owner-only permissions where the OS supports them."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, name = tempfile.mkstemp(prefix='.session-', dir=path.parent)
    try:
        with os.fdopen(fd, 'w', encoding='utf-8') as f:
            json.dump(data, f)
        try:
            os.chmod(name, 0o600)
        except OSError:
            pass
        os.replace(name, path)
    finally:
        Path(name).unlink(missing_ok=True)


def config_path():
    return state_dir() / 'config.json'


def valid_term(year, semester):
    """Positive academic-year id; semester id may be -1 (the LMS's "Year long")."""
    year, semester = str(year if year is not None else ''), str(semester if semester is not None else '')
    return year.isdigit() and semester.removeprefix('-').isdigit()


def term_params(path=None):
    """Saved academic year/semester filter, or {} for the LMS's current term."""
    try:
        term = json.loads((path or config_path()).read_text(encoding='utf-8')).get('term')
    except (OSError, ValueError, AttributeError):
        return {}
    if isinstance(term, dict) and valid_term(term.get('academic_year_id'), term.get('semester')):
        return {'academic_year_id': str(term['academic_year_id']), 'semester': str(term['semester'])}
    return {}


def load_session(path=None):
    try:
        data = json.loads((path or session_path()).read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return None
    return data if isinstance(data, dict) and isinstance(data.get('token'), str) and data['token'] else None


def clear_session(path=None):
    (path or session_path()).unlink(missing_ok=True)


def url_for(path, params=None):
    url = path if '://' in path else API + path.lstrip('/')
    parsed = urlparse(url)
    if parsed.scheme != 'https' or parsed.hostname != HOST:
        raise ValueError('Refusing request outside ' + HOST)
    query = {k: v for k, v in (params or {}).items() if v is not None}
    return url + ('&' if parsed.query else '?') + urlencode(query) if query else url


def decode(response):
    with response as r:
        body = r.read()
    return json.loads(body.decode('utf-8')) if body else None


def error_message(e):
    """Server-provided message only; never echoes request bodies or tokens."""
    try:
        data = json.loads(e.read().decode('utf-8'))
        for key in ('message', 'detail', 'error'):
            if isinstance(data, dict) and isinstance(data.get(key), str):
                return data[key][:200]
    except (ValueError, OSError, UnicodeDecodeError):
        pass
    return 'HTTP ' + str(e.code)


def find_token(data):
    """Locate the bearer token in a sign-in response without assuming one exact shape."""
    if isinstance(data, dict):
        for key in ('token', 'access_token', 'accessToken'):
            if isinstance(data.get(key), str) and data[key]:
                return data[key]
        for key in ('data', 'result', 'user'):
            found = find_token(data.get(key))
            if found:
                return found
    return None


def selected_institution(data):
    """Institution id the LMS chose for this user (user_info.selected_institution), if numeric."""
    value = data.get('user_info', {}).get('selected_institution') if isinstance(data, dict) and isinstance(data.get('user_info'), dict) else None
    if isinstance(value, dict):
        value = value.get('id')
    return str(value) if type(value) in (int, str) and str(value).isdigit() else None


def login(username, password, institution=DEFAULT_INSTITUTION, opener=urlopen, path=None):
    """Exchange credentials for a token, save only the token, return the session."""
    if not username or not password:
        raise ValueError('Login and password are required.')
    # Same body as the LMS login form: an email address signs in as EMAIL, anything else as ID.
    kind = 'EMAIL' if '@' in username else 'ID'
    body = json.dumps({'username': username, 'password': password, 'type': kind}).encode('utf-8')
    request = Request(url_for('signin'), data=body, method='POST', headers={
        'Content-Type': 'application/json', 'Accept': 'application/json, text/plain, */*',
        'Accept-Language': 'en', 'institution': institution, 'User-Agent': AGENT})
    try:
        data = decode(opener(request, timeout=45))
    except HTTPError as e:
        raise RuntimeError('Login failed: ' + error_message(e)) from None
    except URLError:
        raise RuntimeError('Cannot reach the LMS. Check your internet connection.') from None
    token = find_token(data)
    if not token:
        raise RuntimeError('Login failed: the LMS did not return a session token.')
    session = {'token': token, 'institution': selected_institution(data) or str(institution), 'username': username,
               'saved_at': datetime.now(timezone.utc).isoformat()}
    write_private(path or session_path(), session)
    return session


class Client:
    def __init__(self, session, opener=urlopen, path=None):
        self.session, self.opener, self.path = session, opener, path

    def headers(self, extra=None):
        headers = {'Authorization': 'Bearer ' + self.session['token'],
                   'institution': str(self.session.get('institution') or DEFAULT_INSTITUTION),
                   'Accept-Language': 'en', 'Accept': 'application/json, text/plain, */*',
                   'User-Agent': AGENT}
        headers.update(extra or {})
        return headers

    def send(self, request, timeout=60):
        try:
            return decode(self.opener(request, timeout=timeout))
        except HTTPError as e:
            if e.code == 401:
                clear_session(self.path)
                raise SessionExpired('Your LMS session expired. Run `udea login` again.') from None
            raise RuntimeError('LMS request failed: ' + error_message(e)) from None
        except URLError:
            raise RuntimeError('Cannot reach the LMS. Check your internet connection.') from None

    def get(self, path, params=None):
        return self.send(Request(url_for(path, params), headers=self.headers()))

    def post(self, path, payload=None, method='POST'):
        body = json.dumps(payload or {}).encode('utf-8')
        return self.send(Request(url_for(path), data=body, method=method,
                                 headers=self.headers({'Content-Type': 'application/json'})))

    def upload(self, path, files, field='files'):
        """multipart/form-data upload of local files; returns the parsed JSON response."""
        boundary = 'udea' + uuid.uuid4().hex
        parts = []
        for file in files:
            file = Path(file)
            kind = mimetypes.guess_type(file.name)[0] or 'application/octet-stream'
            name = file.name.replace('"', '_').replace('\r', '_').replace('\n', '_')
            parts.append(('--' + boundary + '\r\nContent-Disposition: form-data; name="' + field +
                          '"; filename="' + name + '"\r\nContent-Type: ' + kind + '\r\n\r\n').encode('utf-8'))
            parts.append(file.read_bytes())
            parts.append(b'\r\n')
        parts.append(('--' + boundary + '--\r\n').encode('utf-8'))
        request = Request(url_for(path), data=b''.join(parts), method='POST', headers=self.headers(
            {'Content-Type': 'multipart/form-data; boundary=' + boundary}))
        return self.send(request, timeout=600)


def uploaded_sources(data, count):
    """Stored file addresses ("src") from a /media/upload/react reply; exactly one per uploaded file."""
    if isinstance(data, dict):
        data = next((data[k] for k in ('data', 'files', 'results', 'items') if isinstance(data.get(k), list)), [data])
    found = [x.get('src') for x in (data if isinstance(data, list) else []) if isinstance(x, dict)]
    if len(found) != count or not all(isinstance(src, str) and src for src in found):
        raise RuntimeError('Upload reply did not include a stored address for every file; nothing was submitted.')
    return found


def submit_assessment(api, criteria_id, attempt, files):
    """Upload files, then register them as this attempt's submission (same steps as the LMS form)."""
    sources = uploaded_sources(api.upload('media/upload/react', files), len(files))
    return sources, api.post('assessment/homework', {'attempt': attempt, 'criteria_id': criteria_id, 'files': sources})


def client(opener=urlopen, path=None):
    session = load_session(path)
    if not session:
        raise NotSignedIn('Not signed in. Run `udea login` first.')
    return Client(session, opener, path)
