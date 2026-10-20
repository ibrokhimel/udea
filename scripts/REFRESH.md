# Refresh Materials

Double-click **Refresh Materials.bat** or **UDEA Manager.bat** at the repository root to open the [interactive manager](MANAGER.md), with no automatic downloads. The direct `python scripts/refresh_materials.py` CLI described below remains available and intentionally downloads immediately unless `--check` is passed. Requires Python and the `browser-use` CLI (already installed on this PC). Sign in manually to `https://lms.udea.uz` in Chrome first, or use the manager's Sign in action. If Chrome asks for remote-control permission, approve it yourself. No passwords or session tokens are written by this tool.

- Reads the current modules/lessons from your signed-in browser. Never types login credentials.
- Transfers material files directly with Python, NOT Chrome's download queue. The horse icon marks the automation-controlled Chrome tab.
- Runs once and exits. No scheduler, background watcher, automatic GitHub push, or automatic wiki regeneration is installed.
- Output defaults to `Documents/UDEA-LMS-Synced`, outside the Git repository. Downloads may contain original embedded teacher API keys; do not commit the sync folder without sanitizing it.
- Saves module/week structure and a manifest with SHA-256, ETag and Last-Modified.
- Uses HTTP conditional requests to skip unchanged files. If reliable validators are absent, downloads to temporary storage and compares SHA-256; this can still use bandwidth even when the final content is unchanged.
- Detects new file IDs, changed URLs, changed content and local corruption. Keeps prior versions under `_versions/` before replacing content.
- Does not delete anything removed from the LMS; reports it as no longer listed.
- Saves external lesson links separately in `_sync/external-links.json`.
- Reports failures honestly and exits nonzero. The existing Programming week 2 `no-name` placeholder returns 403 and is reported; it is not silently counted as a download.
- Same-named materials get deterministic suffixes instead of overwriting one another.
- On failure or interruption, rerun to resume. After a force-kill, verify no refresh process remains before deleting `_sync/running.lock`.

Commands from repository root:

```text
python scripts/refresh_materials.py --check
python scripts/refresh_materials.py
python scripts/refresh_materials.py --deep
python scripts/refresh_materials.py --output "D:/UDEA"
python scripts/refresh_materials.py --module "Exact module name" --exclude-videos
python -m unittest discover -s tests -v
```

`--check` reads inventory only; it does not probe remote content changes. It compares metadata to the last successful snapshot, and failed login/read attempts preserve that cache. `--deep` ignores HTTP validators and checks the full remote file content. LMS-provided sizes are only hints, never assumed to equal actual downloaded size. Repeat `--module` to select multiple exact module names; `--exclude-videos` filters common video extensions; `--limit N` bounds the selected entry count. Ctrl+C during downloads saves completed progress, cleans unique scratch files, records `cancelled: true`, and returns exit code 130 (normal failures return 1). Rerun to resume/revalidate, not byte-range resume. No-longer-listed files are never deleted.

Local `_sync/` files contain material URLs, not passwords. Keep them private. The tool depends on the current Edulab LMS response format and existing browser-use setup.
