# Answering questions about my university (UDEA LMS)

When I ask about my timetable, exams, deadlines, marks, attendance, modules,
materials, calendar or library, get the answer live with the `udea` command.
It is on PATH; from this folder `python scripts/udea.py` also works.

## Rules

- Fetch only what the question needs: one command, with `--json`. Never run
  `udea sync` or `udea export` to answer a question.
- Answer from the JSON `data`. Mention `fetched_at` when timing matters, and
  pass on anything in `warnings`.
- Never invent dates, marks or deadlines. Missing or `null` means unknown,
  not zero. Mark `TBA` means not published.
- Dashboard dates are LMS calendar dates, not guaranteed submission deadlines.
- The timetable covers only `week_start` to `week_end`.
- If a reply has `"error"` saying I'm not signed in or my session expired,
  tell me to run `udea login`. Never ask for or type my password yourself.
- Several accounts can be saved (`udea accounts --json`). Commands use the
  active one; say whose data you answered with. For someone else's saved
  account add `--account ID` to that one command instead of switching.
- Read-only by default. Never run `udea submit`, `udea logout`, `udea switch`
  or `udea term YEAR SEM` unless I explicitly ask for that exact action.
  `udea submit` asks me to type yes; let me answer it myself.

## Which command

| Question | Command |
|---|---|
| Classes today | `udea today --json` |
| Timetable this week | `udea week --json` |
| Exams, deadlines, upcoming dates | `udea dates --json` |
| Events in a month / exam weeks | `udea calendar --month YYYY-MM --json` (or `--all`) |
| Marks per assessment | `udea grades --json` |
| Credits, overall marks, average | `udea results --json` |
| Attendance / absences | `udea attendance --json` (totals per module only) |
| My modules, teachers, credits | `udea modules --json` |
| Assessments of one module | `udea assessments MODULE --json` |
| Materials of one module | `udea lessons MODULE --json` |
| Find a library book | `udea library WORDS --json` (no words: categories) |
| Who am I / my group | `udea whoami --json` |
| Which accounts are saved, which is active | `udea accounts --json` |
| Which term is selected, term list | `udea term --json` |

`MODULE` is the number from `udea modules` or part of a module code or title
(for example `PRG` or `Software`).

Downloading opens files on my PC: run `udea get MODULE FILE` or
`udea book ID` only when I ask for the file.

## JSON reply

```json
{"fetched_at": "UTC time", "source": "LMS request", "term": "current or {academic_year_id, semester}",
 "data": "...", "warnings": ["..."]}
```

On failure: `{"error": "message", "data": null}` and exit code 1.
