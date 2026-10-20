# UDEA Materials Manager

Double-click **UDEA Manager.bat** or **Refresh Materials.bat**. Both now open the full-screen **black-and-white keyboard UI**, not the old numbered input menu and not an immediate download. Uses `prompt_toolkit` and `rich` (already installed on this PC), plus the existing Python and `browser-use` setup.

## Keyboard controls

- **Up / Down** (or **j / k**) moves the menu highlight; **Enter** opens the selected action.
- **Space** ticks modules; **a** selects or clears all; **Enter** confirms a nonempty selection.
- **Tab / Shift+Tab** moves focus in confirmation dialogs; **Enter** activates the focused button.
- **Backspace**, **Esc** or **q** goes back from a results panel; Backspace deletes normally when an input field is present, and does not exit the home screen. **q** exits from home.
- Results panels support arrow keys, Page Up/Down, mouse scrolling and a scrollbar.
- The home panel shows saved entries, unique contents, destination, cache age, contextual help and the most recent action status. Download progress uses a monochrome live spinner plus filename/entry progress; Ctrl+C cancellation and all backend safeguards remain unchanged.

Run `python scripts/udea_tui.py` for the styled UI. `python scripts/udea_manager.py` remains the plain numbered fallback for redirected input, screen readers, minimal terminals or automated smoke tests. No browser opens and nothing downloads on startup in either interface.

## Menu

- **1 Sign in / check session:** opens the real `https://lms.udea.uz/dashboard` Chrome page. Enter credentials only there, then press Enter in the terminal. The manager checks authorization against the LMS and displays only signed-in/not-signed-in status. Approve any Chrome connection prompt yourself. The tool never asks for, reads, prints, or stores your password. The existing browser session authenticates requests in browser memory; no token is exported to Python or persisted by the tool. Startup does not check login or open a browser.
- **2 Check updates:** uses your signed-in browser to refresh module/lesson metadata, then reports new, changed (name, URL, size hint, module/folder), and no-longer-listed entries compared with the previous successful snapshot. **No material files are downloaded and unchanged metadata does not prove unchanged contents.** A failed login/read preserves the last successful cache. Metadata reports are `_sync/check.json`.
- **3 Local statistics:** offline, per module. Shows cached LMS entries, existing manifest-tracked local entries, distinct local paths, actual file bytes, extension counts, and unique SHA-256 content hashes computed locally. Duplicate entries/content are not necessarily duplicate disk paths. Missing cache means LMS counts are unknown (`null`), not zero. Untracked files and `_versions` backups are excluded. Hashing large files can take a moment; it never uses the network.
- **4 Download selected modules or all:** optionally refresh inventory first, or deliberately use the displayed-age cache. Enter module numbers separated by commas, or `all`. Optionally exclude common video extensions and choose deep checking. Review entry count, destination and LMS size estimate, then type **yes** to start. Size hints are not reliable actual lengths; unknown-size entries are identified. Normal conditional HTTP checks may transfer full files if validators are absent. Deep checking ignores validators and transfers full remote contents for SHA-256 comparison.
- **5 Open local folder:** opens the current destination in Explorer only when selected.
- **6 Reports and version backups:** offline display of last download/cancellation report, metadata report, and backup filenames under `_versions`. No files are restored or removed automatically.
- **7 Change destination:** accepts an absolute folder outside this repository, requires `yes`, and remembers it in `%LOCALAPPDATA%/UDEA-Manager/config.json`. It does not move, copy or delete the old folder. Changing to a new destination starts a separate cache/manifest there. Select the original folder again to reuse its existing data.
- **0 Exit:** does nothing else. Invalid menu input is rejected safely. Ctrl+C at a prompt cancels that action; Ctrl+C at the main menu exits.

The header always shows destination, offline cache age in seconds and the fact that metadata is not a content check. It never claims a cached login is currently valid. No background task, scheduler, GitHub push, or automatic download is installed.

## Personal university knowledge base

The styled menu adds **Sync my university** and **Read my AI context**. The former asks permission, then exports allowlisted academic profile, current timetable, module/assessment dates and attendance from your signed-in LMS; the latter reads the latest export offline. The plain fallback uses options **8** and **9**. Both export locally to `<download folder>/_personal/`, never to GitHub. See [UNIVERSITY_SYNC.md](UNIVERSITY_SYNC.md) and the repo's [AI_START_HERE.md](../AI_START_HERE.md) for using the files with any AI. Start from `_personal/index.md`, check fetched timestamps and the timetable week, and do not treat assessment start times as submission deadlines.

## Downloads and recovery

Default destination: `C:/Users/User/Documents/UDEA-LMS-Synced`. Original course folders are untouched. File layout, stable material keys, HTTP validators and SHA-256 manifest are shared with the existing refresh CLI. Old content is copied to timestamped `_versions` folders before replacement. Same-name/case-insensitive filename collisions receive deterministic suffixes. Scratch transfers use unique temporary files and do not overwrite legitimate `.part`-named materials.

Progress shows filename and entry number, including while a large entry is being transferred. Press **Ctrl+C** once to stop: an in-flight scratch file is cleaned up, completed entries are checkpointed to `_sync/manifest.json`, and `_sync/last-run.json` records `cancelled: true` separately from failures. Choose Download again to resume/revalidate; completed files are retained, but full transfers may still be necessary. Interrupted single files restart rather than resuming byte ranges. Failed entries are retried up to three times and recorded honestly. The known no-name week-2 placeholder may still return HTTP 403.

After a force-kill, verify no other refresh process is running before manually removing a stale `_sync/running.lock`. Do not delete original materials to recover. Nothing removed from the LMS is deleted locally. `_sync` files contain private material URLs and should remain private; downloaded teaching files may contain embedded secrets and must not be committed unsanitized.

## Commands and safe smoke checks

From repository root (the `printf` examples use Git Bash):

```text
python scripts/udea_manager.py
python scripts/udea_manager.py --output "D:/UDEA"
printf '0\n' | python scripts/udea_manager.py
printf 'invalid\n0\n' | python scripts/udea_manager.py
printf '3\n0\n' | python scripts/udea_manager.py
python -m unittest discover -s tests -v
```

`--output` overrides the destination for that session, without changing the saved setting. Both BAT launchers forward manager arguments. For the original explicitly noninteractive downloader and its `--check`, `--deep`, `--limit`, `--module`, and `--exclude-videos` options, see [REFRESH.md](REFRESH.md). That direct CLI intentionally still downloads immediately unless `--check` is passed; the BAT launchers never call it.
