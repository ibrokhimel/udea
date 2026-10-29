# UDEA Console

The UDEA LMS in your terminal: timetable, dates, grades, attendance, modules and materials, plus bulk material sync and a local, vendor-neutral knowledge base usable by any AI. No browser needed.

This repository contains **extractor/manager source code, tests and usage documentation only**. Downloaded course files, module handbooks, study notes, coursework projects and personal exports are not tracked.

## Start

Requires Python 3.10+. Install the menu dependencies once, then sign in from the console:

```bash
python -m pip install -r scripts/requirements-tui.txt
python scripts/udea.py login
```

Your password is sent only to the LMS sign-in request and is never saved. Only the returned session token is kept, in `%LOCALAPPDATA%/UDEA-Manager/accounts/<ID>.json`; when it expires the app asks you to log in again. `udea logout` deletes it.

### Several accounts

Run `udea login` once per student. The latest login becomes the active account, and every command uses it.

```text
udea accounts                  saved accounts; * marks the active one
udea switch 50000375           make another saved account active
udea --account 50000375 today  run one command as another account, without switching
udea logout [ID] [--all]       sign out of the active (or given, or every) account
```

Each account keeps its own download folder and term, so two students' materials and AI exports never mix. The first account uses `Documents/UDEA-LMS-Synced`; others get `Documents/UDEA-LMS-Synced-<ID>`. A folder that already holds another student's AI export is never given to a different account. `udea folder PATH` and `udea term` change only the active account. A login saved by an older version is moved into `accounts/` automatically.

On Windows, `udea.bat` at the repository root runs the same command; add the repository folder to `PATH` to type `udea` anywhere.

```text
udea                    full-screen menu
udea today | week       timetable
udea dates              upcoming dates and assessment schedule
udea calendar           this month's university calendar (`--month 2026-12`, `--all`)
udea grades             marks per assessment and overall
udea results            credits, overall marks and credit-weighted average
udea attendance         absence hours per module
udea modules            numbered module list
udea lessons 2          materials of module 2 (or a code, e.g. `udea lessons PRG`)
udea get 2 5            download material 5 of module 2, then open it (`--no-open` to skip)
udea assessments 2      numbered assessments of module 2 and whether each has an upload box
udea submit 2 1 a.pdf   hand in files for assessment 1 of module 2 (shows a summary; type yes)
udea library python     search the e-library (no words: list categories; `--category`, `--limit`)
udea book 3756370       download a library book, then open it (`--no-open` to skip)
udea sync [--check]     bulk material sync with version backups
udea export             personal AI-context export
udea term               list terms; `udea term YEAR_ID SEMESTER` to choose, `udea term clear` for current
udea folder [PATH]      show or choose where downloads go (`--open` opens it in Explorer)
```

### With an AI

Every read command takes `--json` and fetches only its own data, live: `udea attendance --json` asks the LMS for attendance and nothing else, and prints `{"fetched_at", "source", "term", "data", "warnings"}`. Errors print `{"error", "data": null}`.

[`AGENTS.md`](AGENTS.md) tells terminal AIs (Codex, Gemini CLI, and Claude Code via [`CLAUDE.md`](CLAUDE.md)) which command answers which question and what they must not do (submit, change terms or ask for your password). Open your AI in this folder and ask normally, e.g. "what's my attendance?".

On Windows, double-click **UDEA Manager.bat**. **Refresh Materials.bat** also opens the manager by default. Arrow keys and Enter navigate; Backspace goes back outside text fields. Nothing opens or downloads automatically on startup.

The plain numbered fallback is `python scripts/udea_manager.py`.

## What it does

- Console sign-in with a saved session token (never the password).
- Timetable, dates, grades, attendance and lesson materials as quick commands.
- Discover course materials, check for changes and download selected modules.
- Preserve older file versions, validate transfers and resume safely.
- **Sync my university:** export an allowlisted academic profile, modules/assessments, timetable, calendar dates and attendance to local Markdown and JSON.
- **Read my AI context:** view the latest personal export offline.

Default output: `~/Documents/UDEA-LMS-Synced`, configurable in the manager. The stable personal-context entrypoint is `<download folder>/_personal/index.md`.

A local AI can read those exported files when granted access. For web-chat AI tools, upload the selected Markdown/JSON files yourself; they cannot automatically read your PC. Exports include timestamps, sources and uncertainty warnings. A weekly timetable is not an indefinitely recurring schedule, and an assessment start date is not necessarily a submission deadline.

## Code and documentation

- [`scripts/udea_tui.py`](scripts/udea_tui.py) — keyboard manager.
- [`scripts/udea_manager.py`](scripts/udea_manager.py) — shared operations and plain CLI.
- [`scripts/refresh_materials.py`](scripts/refresh_materials.py) — material discovery and safe incremental downloads.
- [`scripts/university_sync.py`](scripts/university_sync.py) — personal academic context exporter.
- [`scripts/MANAGER.md`](scripts/MANAGER.md) — manager controls and workflow.
- [`scripts/REFRESH.md`](scripts/REFRESH.md) — material refresh details.
- [`scripts/UNIVERSITY_SYNC.md`](scripts/UNIVERSITY_SYNC.md) — personal-export schema, privacy and use with any AI.
- [`tests/`](tests/) — automated regression tests with synthetic fixtures.

## Tests

```bash
python -m unittest discover -s tests -v
python -m compileall -q scripts tests
```

Tests use synthetic data only and never contact the LMS. The API client and exporters use Python's standard library; the menu uses `prompt_toolkit` and `rich`.

## Privacy and existing local content

Downloads, personal data, authentication state and runtime outputs belong outside Git. The exporter refuses personal-export destinations inside Git checkouts. No passwords or login tokens are exported. Sharing personal files with an AI provider is your choice, not automatic.

Previously tracked `materials/`, `requirements/`, `study/`, `projects/`, `catalog/` and `AI_START_HERE.md` are now ignored; their existing local copies are retained. This is a normal cleanup of the current branch, **not a purge of older commits or the historical `materials-v1` release**.
