# UDEA Course Wiki: Schema

## Domain
ibo's Semester 1 (Fall 2026) courses at UDEA (Coventry University partnership, Tashkent).
Source files: `C:/Users/User/Documents/UDEA-LMS` (original downloads, never edited).

## Layers
- `raw/<module>/<week>/<file>.md`: full extracted text of every source file (OCR for scans). Immutable.
- `wiki/`: the curated study layer, written in plain clear English.
  - `wiki/index.md`: master map of everything
  - `wiki/<module-code>/overview.md`: module summary, assessments, teachers, books, week list
  - `wiki/<module-code>/week-NN-<slug>.md`: one page per week: topics, key ideas explained, definitions, formulas, examples, exercises, sources
  - `wiki/<module-code>/assessments.md`: coursework/test briefs: what to submit, deadlines, marking criteria
  - `wiki/glossary.md`: A–Z key terms across all modules, each linking to the week page
- `tools/`: extract.py, build_index.py, search.py, search.db (full-text search over raw + wiki)

## Module codes (folder names)
- `ude4001cm`: Software Design
- `ude4039cm`: ITB Activity Led Learning Project 1
- `ude4049cm`: Business Decision Making
- `ude4051cm`: Business Fundamentals
- `ude4070cm`: Fundamentals of Business Programming

## Page rules
- YAML frontmatter: title, module, week, type (overview|week|assessments|glossary|index), sources (list of raw/ paths)
- Explain like a good tutor: short paragraphs, bullets, worked examples. No filler.
- Every key fact cites its source file in parentheses, e.g. `(raw/ude4049cm/02-week-2-balance-sheet/7-0.docx.md)`.
- Use `[[wikilinks]]` between pages (path without .md, e.g. `[[ude4049cm/week-02-balance-sheet]]`).
- Never invent content not in the sources; if the source is unclear (bad OCR), say so.
- Pages under ~250 lines; split if longer.
