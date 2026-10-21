# UDEA Data Extractor

Tools for collecting course materials and personal academic context from UDEA's LMS into a local, vendor-neutral knowledge base usable by any AI.

This repository contains **extractor/manager source code, tests and usage documentation only**. Downloaded course files, module handbooks, study notes, coursework projects and personal exports are not tracked.

## Start

Install Python and the existing `browser-use` CLI, connected to your normal Chrome. Sign in to the LMS manually; never put credentials in this repository.

For the black-and-white keyboard manager:

```bash
python -m pip install -r scripts/requirements-tui.txt
python scripts/udea_tui.py
```

On Windows, double-click **UDEA Manager.bat**. **Refresh Materials.bat** also opens the manager by default. Arrow keys and Enter navigate; Backspace goes back outside text fields. Nothing opens or downloads automatically on startup.

The plain numbered fallback is `python scripts/udea_manager.py`.

## What it does

- Open your normal Chrome for manual LMS sign-in and check the session.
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

Node is required only for the test that exercises the JavaScript privacy projection. Personal export code otherwise uses Python's standard library and the existing browser-use CLI.

## Privacy and existing local content

Downloads, personal data, authentication state and runtime outputs belong outside Git. The exporter refuses personal-export destinations inside Git checkouts. No passwords or login tokens are exported. Sharing personal files with an AI provider is your choice, not automatic.

Previously tracked `materials/`, `requirements/`, `study/`, `projects/`, `catalog/` and `AI_START_HERE.md` are now ignored; their existing local copies are retained. This is a normal cleanup of the current branch, **not a purge of older commits or the historical `materials-v1` release**.
