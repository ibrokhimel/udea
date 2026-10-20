# UDEA — courses, requirements & projects

Private, vendor-neutral university knowledge base for **any AI**: original course sources, study notes, assignment requirements and projects. Optional personal academic exports add student context, timetable and upcoming assessment dates locally, with provenance and freshness information.

The manager is a collection/refresh tool, not the purpose of the database. An AI should use these sources to answer questions about university life, study content and academic commitments.

## Start here

- **[AI start-here guide](AI_START_HERE.md)** — one entry point for any AI: where to find personal context, course knowledge and project work, with source and freshness rules.

- **[UDEA Materials Manager](scripts/MANAGER.md)** — double-click `UDEA Manager.bat` for login, check-only scans, module statistics and controlled downloads. Nothing downloads on startup.
- **[Personal university context](scripts/UNIVERSITY_SYNC.md)** — use **Sync my university** to export your profile, timetable, assessments and attendance into your local materials folder. Start an AI at `_personal/index.md`; personal exports are excluded from Git.
- **[Study map](study/wiki/index.md)** — browse all five modules and weekly topics.
- **[Glossary A–L](study/wiki/glossary.md)** / **[M–Z](study/wiki/glossary-part-2.md)** — clear definitions linked to lessons.
- **[Assignment briefs & handbooks](requirements/)** — original documents, grouped by module.
- **[ITB project: Xiaomi](projects/itb-project-1/START_HERE.md)** — research, planning, phone dataset and learning demo.
- **[Download every original course file, including videos](../../releases/tag/materials-v1)** — complete archive attached to the private release.

## Modules

| Module | Study notes | Original materials |
|---|---|---|
| Software Design | [Overview](study/wiki/ude4001cm/overview.md) | [Files](materials/UDE4001CM%20Software%20Design/) |
| ITB Activity Led Learning Project 1 | [Overview](study/wiki/ude4039cm/overview.md) · [CW1/CW2 requirements](study/wiki/ude4039cm/assessments.md) | [Files](materials/UDE4039CM%20ITB%20Activity%20Led%20Learning%20Project%201/) |
| Business Decision Making | [Overview](study/wiki/ude4049cm/overview.md) | [Files](materials/UDE4049CM%20Business%20Decision%20making/) |
| Business Fundamentals | [Overview](study/wiki/ude4051cm/overview.md) | [Files](materials/UDE4051CM%20Business%20Fundamentals/) |
| Fundamentals of Business Programming | [Overview](study/wiki/ude4070cm/overview.md) | [Files](materials/UDE4070CM%20Fundamentals%20of%20Business%20Programming/) |

## Folder layout

```text
requirements/                  Original assignment briefs and module handbook
materials/<module>/<week>/     Original documents, slides, books and examples
study/
  wiki/                        Curated weekly notes, assessment guides and glossary
  raw/                         Extracted text/OCR, linked to original sources
  tools/                       Full-text search, extraction and index rebuild tools
  Ask UDEA.bat                 Windows Claude Code study-chat launcher
projects/
  itb-project-1/
    00_prep/                   Planning, research and explicitly labelled learning demo
    01_data/                   Phone CSV and data notes
    02_my_work/                Student's own report, diagrams, program and test evidence
catalog/                       Source inventory, sizes and SHA-256 checksums
```

Videos are in the release archive instead of Git history, because one exceeds GitHub's 100 MB per-file limit. Every original source file is represented in [the inventory](catalog/materials.json). The archive includes the full original directory layout; PHP API-key values have been replaced with placeholders in uploaded copies.

## Ask questions locally

With Claude Code already installed and signed in, double-click `study/Ask UDEA.bat`. This uses your existing Claude account and its applicable usage limits. Alternatively ask your preferred coding assistant to read `study/wiki/index.md` and cite the relevant source material.

Full-text search (Python standard library only):

```bash
python study/tools/search.py "balance sheet" --module UDE4049 -n 5
python study/tools/build_index.py
```

The source extractor is a snapshot of the original local workflow and may require source/output path adjustment on another machine. Notes/OCR can contain mistakes: the original brief controls requirements. Old model comparisons and source-derived prices in the project prep must be reverified before use. Project logs are draft planning artifacts, not verified evidence of student activity.

## Coursework integrity and privacy

Study notes and learning examples are AI-assisted, not student-authored submissions. Keep your own drafts and contribution evidence separate in `02_my_work/`; follow each brief's AI rules. No authorship or activity history has been fabricated for this repository.

Keep this repository private. Course documents/textbooks remain their respective owners' materials; no redistribution license is granted. No credentials, authentication files, chat histories or runtime logs are included. Local original source folders were not modified.
