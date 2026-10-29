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
    """Pre-multi-account single session file; migrated into accounts/ on first use."""
    return state_dir() / 'session.json'


def accounts_dir():
    return state_dir() / 'accounts'


ACCOUNT = None  # `udea --account ID` override for this process only


def use_account(account):
    global ACCOUNT
    ACCOUNT = check_account(account) if account else None


def check_account(account):
    account = str(account).strip()
    if not account or len(account) > 100 or not all(c.isalnum() or c in '._@-' for c in account) or account.strip('.') == '':
        raise ValueError('Invalid account id: ' + repr(account))
    return account


def account_file(account):
    return accounts_dir() / (check_account(account) + '.json')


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


def default_destination(account=None):
    """Documents/UDEA-LMS-Synced, or a sibling "-<account>" folder so accounts never share files."""
    base = Path.home() / 'Documents' / 'UDEA-LMS-Synced'
    return base if account is None else base.with_name(base.name + '-' + check_account(account))


def read_config(path=None):
    try:
        data = json.loads((path or config_path()).read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return {}
    return data if isinstance(data, dict) else {}


def write_config(data, path=None):
    write_private(path or config_path(), data)


def read_session_file(path):
    try:
        data = json.loads(path.read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return None
    return data if isinstance(data, dict) and isinstance(data.get('token'), str) and data['token'] else None


def migrate_legacy(path=None):
    """Move a pre-multi-account session.json into accounts/, keeping its folder and term."""
    legacy = read_session_file(session_path())
    if not legacy:
        return
    try:
        account = check_account(legacy.get('username') or 'default')
    except ValueError:
        account = 'default'
    if not read_session_file(account_file(account)):
        write_private(account_file(account), legacy)
    config = read_config(path)
    settings = config.setdefault('accounts', {}).setdefault(account, {})
    if 'term' not in settings and isinstance(config.get('term'), dict):
        settings['term'] = config['term']
    config.setdefault('active', account)
    write_config(config, path)
    assign_destination(account, path)
    session_path().unlink(missing_ok=True)


def saved_accounts(path=None):
    migrate_legacy(path)
    folder = accounts_dir()
    return sorted(p.stem for p in folder.glob('*.json') if read_session_file(p)) if folder.is_dir() else []


def active_account(path=None):
    """`--account` override, else the saved active account, else the only saved one, else None."""
    saved = saved_accounts(path)
    if ACCOUNT:
        if ACCOUNT not in saved:
            raise NotSignedIn('No saved login for account ' + ACCOUNT + '. Run `udea login ' + ACCOUNT + '`.')
        return ACCOUNT
    active = read_config(path).get('active')
    if active in saved:
        return active
    return saved[0] if len(saved) == 1 else None


def set_active(account, path=None):
    account = check_account(account)
    if account not in saved_accounts(path):
        raise ValueError('No saved login for ' + account + '; see `udea accounts`.')
    config = read_config(path)
    config['active'] = account
    write_config(config, path)
    return account


def account_settings(account=None, path=None):
    """Settings for one account (default: active), over any pre-multi-account global values."""
    config = read_config(path)
    account = account or active_account(path)
    merged = {k: config[k] for k in ('destination', 'term') if k in config}
    merged.update(config.get('accounts', {}).get(account, {}) if account else {})
    return merged


def update_account_settings(values, account=None, path=None):
    """Set (or, with None, remove) settings for one account; without any account, the global ones."""
    config = read_config(path)
    account = account or active_account(path)
    target = config.setdefault('accounts', {}).setdefault(account, {}) if account else config
    for key, value in values.items():
        if value is None:
            target.pop(key, None)
        else:
            target[key] = value
    write_config(config, path)


def folder_owner(folder):
    """Student id of the personal AI export already in a download folder, if any."""
    state = Path(folder) / '_personal'
    try:
        snapshot = json.loads((state / 'latest.json').read_text(encoding='utf-8'))['snapshot']
        profile = json.loads((state / 'snapshots' / snapshot / 'university.json').read_text(encoding='utf-8'))['profile']
        owner = profile.get('username')  # the LMS sends student ids as numbers
        return str(owner) if type(owner) in (str, int) and str(owner) else None
    except (OSError, ValueError, KeyError, TypeError):
        return None


def assign_destination(account, path=None):
    """Give an account its own download folder; existing choices are kept.

    The shared default goes to the first account that claims it, unless that folder
    already holds another student's export; then the account gets its own sibling folder.
    """
    config = read_config(path)
    settings = config.setdefault('accounts', {}).setdefault(account, {})
    if 'destination' in settings:
        return settings['destination']
    taken = {str(Path(s['destination'])) for other, s in config['accounts'].items() if other != account and s.get('destination')}
    shared = str(Path(config.get('destination') or default_destination()))
    free = shared not in taken and folder_owner(shared) in (None, account)
    settings['destination'] = shared if free else str(default_destination(account))
    write_config(config, path)
    return settings['destination']


def term_params(path=None):
    """Saved academic year/semester filter for the active account, or {} for the LMS's current term."""
    term = account_settings(path=path).get('term')
    if isinstance(term, dict) and valid_term(term.get('academic_year_id'), term.get('semester')):
        return {'academic_year_id': str(term['academic_year_id']), 'semester': str(term['semester'])}
    return {}


def load_session(path=None):
    """Session from an explicit file, or the active account's session."""
    if path:
        return read_session_file(path)
    account = active_account()
    return read_session_file(account_file(account)) if account else None


def clear_session(path=None, account=None):
    """Remove one saved session (default: active account). Its folder and term settings are kept."""
    if path:
        path.unlink(missing_ok=True)
        return None
    account = account or active_account()
    if not account:
        return None
    account_file(account).unlink(missing_ok=True)
    config = read_config()
    if config.get('active') == account:
        rest = saved_accounts()
        config['active'] = rest[0] if rest else None
        write_config(config)
    return account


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
    info = data.get('user_info') if isinstance(data, dict) and isinstance(data.get('user_info'), dict) else {}
    # The LMS's own username keeps one account per student even if they sign in by email.
    account = info.get('username') if isinstance(info.get('username'), str) and info.get('username') else username
    session = {'token': token, 'institution': selected_institution(data) or str(institution), 'username': account,
               'saved_at': datetime.now(timezone.utc).isoformat()}
    if path:
        write_private(path, session)
        return session
    migrate_legacy()
    write_private(account_file(account), session)
    assign_destination(account)
    set_active(account)
    return session


class Client:
    def __init__(self, session, opener=urlopen, path=None, account=None):
        self.session, self.opener, self.path, self.account = session, opener, path, account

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
                clear_session(self.path, self.account)
                who = ' ' + self.account if self.account else ''
                raise SessionExpired('Your LMS session' + (' for' + who if who else '') + ' expired. Run `udea login' + who + '` again.') from None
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
    account = None if path else active_account()
    session = load_session(path) if path else (read_session_file(account_file(account)) if account else None)
    if not session:
        several = not path and len(saved_accounts()) > 1
        raise NotSignedIn('Several accounts are saved; choose one with `udea switch ID` or `udea --account ID ...`.'
                          if several else 'Not signed in. Run `udea login` first.')
    return Client(session, opener, path, account)
