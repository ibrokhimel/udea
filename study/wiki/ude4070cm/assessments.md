---
title: "UDE4070CM Fundamentals of Business Programming: Assessments"
module: ude4070cm
week: null
type: assessments
sources:
  - raw/ude4070cm/module-info/ude4070cm-fbp-cw2.docx.md
  - raw/ude4070cm/module-info/ude4070cm-fundamentals-of-business-programming.pdf.md
---

# UDE4070CM Assessments

Module: [ude4070cm/overview](overview.md)
*(Paths below shorten `raw/ude4070cm/module-info/` to `raw/.../`.)*

## Summary
| Component | What | Credits | Pass mark |
|---|---|---|---|
| **Tst** | 1-hour online test (LOs 1–3) | 5 | 40% |
| **CW2** | Python data-analysis project + 1000-word report (LOs 1–4) | 10 | 40% |

You must get **≥ 40% in both** components **and** ≥ 40% overall (raw/.../ude4070cm-fundamentals-of-business-programming.pdf.md p.3). No separate brief for the online test was uploaded; the week pages each have a "Likely test points" section built from the lectures.

---

## CW2: Coursework (Pandas + Matplotlib sports-data analysis)

### Assignment information
| Item | Value |
|---|---|
| Module | Fundamentals of Business Programming (UDE4070CM) |
| Title | Coursework |
| Component code | CW2 |
| Category | Written + Artefact; Standard attempt |
| Credit | 10 credits |
| Length | **1000 words** (report) |
| Grading | Percentage 0–100%; **pass = 40%** |
| Due date | **TBA** ("by the end of DAY MONTH 2026": not yet filled in) |
| Author | Rathi Kumar, d.kumar@udea.uz |

(raw/.../ude4070cm-fbp-cw2.docx.md)

### The task
Design a **Python application** that uses **Pandas** and **Matplotlib** to analyse a dataset of **sports performance statistics** for countries and players (player name, country, year, and metrics such as goals, matches played, wins).

**Your dataset depends on the last digit of your student ID:**
| Last digit | Dataset |
|---|---|
| 1 or 6 | Football Statistics (`football_stats.csv`) |
| 2 or 7 | Cricket Player Records (`cricket_records.csv`) |
| 3 or 8 | Olympic Medal Counts (`olympic_medals.csv`) |
| 4 or 9 | Tennis Player Rankings (`tennis_rankings.csv`) |
| 5 or 0 | Basketball Team Performance (`basketball_perf.csv`) |

### Analysis objectives
1. **Data reading:** read the CSV into a Pandas DataFrame.
2. **Statistical analysis:** total wins, average scores, performance trends over time for a country or player.
3. **Visualisation (Matplotlib):** e.g. **bar chart** (total points), **line graph** (performance trends), **pie chart** (win distribution).
4. **Comparison:** compare two players or countries chosen **by user input** and identify key patterns.
5. **Exception handling:** handle invalid year, player name or country input.

### Code documentation
Comments must explain: the purpose of each section; the logic behind your approach; how results are computed and visualised.

### Marks allocation (code, 100 marks)
| # | Requirement | Marks |
|---|---|---|
| 1 | Read a CSV file and store the data in a DataFrame | **5** |
| 2 | Take user input (year, player or country) and calculate **min, max, average** for that selection; show output with **formatted strings** (f-strings) | **25** |
| 3 | Visualise data for a user-selected player or country with Matplotlib | **25** |
| 4 | Compare two players or countries and **plot a comparison graph** | **20** |
| 5 | Exception handling: **custom error messages** for invalid years, players or countries, so the program does not crash | **15** |
| 6 | Comments & documentation: clear explanation of code logic and structure | **10** |

### The report
Content required: **Introduction** (dataset and objectives), **Methodology** (methods and techniques), **Findings** (insights backed by your statistics and charts), **Conclusion** (outcomes and recommendations), **References**.

Recommended structure: a) Table of contents; b) Introduction; c) Major developments; d) Conclusion; e) References; f) Annex.

Style rules:
- Max **1000 words** (excludes contents table, diagrams, figures, tables, references, annex).
- Single spaced, **Arial 12 pt** (brief says "Ariel"), standard margins; bullets sparingly and explained.
- **Module leader's name on the cover.**
- Research- and analysis-based, **not descriptive**.

### What to submit (to the LMS)
1. Python scripts **organised as a pipeline**.
2. Individual written report.
3. The data set(s).

- Upload as **separate files; do not zip/rar**.
- File names: `FunBP_CW2_<ID>` + extension: report `.doc(x)`/`.pdf`, Python `.py`, data `.csv`/`.xls`. Example for ID 500555: `FunBP_CW2_500555.docx`, `FunBP_CW2_500555.py`.

### AI use: category **Amber, "AI used to assist"**
| Use | Allowed? |
|---|---|
| Inspiring (research questions, search terms) | Yes |
| Planning (title, structure, subheadings) | Yes |
| Translating small sections | Yes |
| Finding sources / quizzes | Limited (verify everything yourself) |
| Summarising notes | Limited (revision only) |
| Presenting data (charts/tables) | Limited (guidance only; you make every chart) |
| Proofreading | Limited (you make the final edits) |
| Explaining Python/Pandas/Matplotlib concepts | Limited (learning only, no submitted solutions) |
| **Analysing data** (patterns, stats, conclusions) | **No** |
| **Composing** (code, report text, charts) | **No**: AI must not generate submitted Python code |

You must **acknowledge any AI tools used and what for**, and keep evidence of how your work developed (version-controlled files, journals), since it may be requested if misconduct is suspected.

### Marking & feedback
- Marked by the module team; provisional marks after internal moderation.
- Feedback and grades via the LMS, normally **within 15 working days**.
- LOs assessed: all four (control flow; algorithms; testing & documentation; Pandas).

### Marking criteria (grade bands, condensed)
| Band | Outcome | Key descriptors |
|---|---|---|
| 90–100% (1st) | Meets LOs | Exceptional understanding, creativity, critical/analytical skill; research well beyond minimum; very high accuracy and autonomy; full range of exceptional technical skills |
| 80–89% (1st) | Meets LOs | Outstanding understanding and research; creative flair and originality; clear problem-solving; high accuracy |
| 70–79% (1st) | Meets LOs | Excellent work; thorough research beyond minimum; consistent, substantiated argument; considerable creativity; highly developed technical skills |
| 60–69% (2:1) | Meets LOs | Very good, clear critical analysis; thorough research with little irrelevant material; coherent argument; thorough command of technical skills |
| 50–59% (2:2) | Meets LOs | Good understanding, some critical analysis; some errors and irrelevant material; logical argument; well-developed technical skills |
| 40–49% (3rd) | Meets LOs | Basic understanding; may be incomplete with errors; basic use of resources; sufficient expression |
| 30–39% (Fail) | Fails LOs | Very limited understanding; fundamental errors; weak arguments |
| 20–29% (Fail) | Fails LOs | Clear failure; serious errors, aspects missing |
| 0–19% (Fail) | Fails LOs | Not a serious attempt; virtually no understanding |

(raw/.../ude4070cm-fbp-cw2.docx.md, Assessment Marking Criteria)

### Practical checklist (derived from the brief)
- [ ] Correct dataset for your ID's last digit.
- [ ] `pd.read_csv(...)` into a DataFrame.
- [ ] `input()` for year / player / country, then min, max, mean printed with f-strings.
- [ ] At least one chart for a selected player/country (bar, line, pie).
- [ ] Two-way comparison chart from user input.
- [ ] Custom messages for invalid inputs (the brief asks for exception handling; validate before filtering and avoid crashes on bad input).
- [ ] Comments on every section.
- [ ] Report ≤ 1000 words, Arial 12, module leader on cover, AI use acknowledged.
- [ ] Files named `FunBP_CW2_<ID>.*`, uploaded separately.

**Gap warning:** the uploaded weekly materials (weeks 1–5) do not yet cover Pandas, Matplotlib or `try/except`. Plan to self-study these (e.g. *Learning Python* 5e Part VII "Exceptions and Tools", Ch 33–36, for exceptions) (raw/ude4070cm/01-consolidating-python-advanced-syntax/learning-python-5th-edition.pdf.md, contents).
