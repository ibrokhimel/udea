---
title: "UDE4070CM Fundamentals of Business Programming: Overview"
module: ude4070cm
week: null
type: overview
sources:
  - raw/ude4070cm/module-info/ude4070cm-fundamentals-of-business-programming.pdf.md
  - raw/ude4070cm/module-info/ude4070cm-fbp-cw2.docx.md
  - raw/ude4070cm/01-consolidating-python-advanced-syntax/learning-python-5th-edition.pdf.md
  - raw/ude4070cm/01-consolidating-python-advanced-syntax/lecture-1-python-basic-elements.pptx.md
---

# UDE4070CM Fundamentals of Business Programming: Overview

*(Paths below shorten `raw/ude4070cm/module-info/` to `raw/.../`.)*

## What the module is about
An introduction to **business programming and algorithm design** in **Python**. You learn the core control structures (variables, conditionals, loops, functions) and problem-solving strategies common to most business languages, apply them to tasks, meet professional practices (**testing and documentation**), and finish with **Python Pandas for data analysis** (raw/.../ude4070cm-fundamentals-of-business-programming.pdf.md p.1).

## Key facts (module descriptor)
| Item | Value |
|---|---|
| Level | 4 |
| Learning credits | 20 (assessment credits: 15 in the descriptor table; the CW brief says 10 credits for the coursework) |
| ECTS | 7.5 |
| Total study hours | 200 stated, but the delivery table totals **150** |
| Teaching weeks | 12 |
| Pre-requisites | Standard course entry requirements |
| Coding platform | **Codio** cloud IDE / VM, accessed in a browser, with automated feedback on your code |

(raw/.../ude4070cm-fundamentals-of-business-programming.pdf.md pp.1–2)

**Why the hours don't add up:** the module has only 10 assessment credits of its own; the other 10 go to the ITB Activity Led Learning Project 1 (UDE4039CM), which also assesses this module's content. See [ude4039cm/overview](../ude4039cm/overview.md) (p.2–3).

### Hours by activity
| Activity | Hours | Share |
|---|---|---|
| Lecture | 24 | 16% |
| Seminar | 36 | 24% |
| Self-guided study | 90 | 60% |
| **Total** | **150** | 100% |

(p.2)

## Intended learning outcomes
On completion you should be able to (p.1):
1. Use **basic control flow syntax** to produce working solutions to problems in a programming language.
2. **Reason about simple algorithms**, selecting or creating algorithms to solve specific and generalised problems.
3. Understand the need for, and begin to use, **code testing and documentation** in professional environments.
4. Express, implement and use **Python Pandas for data analysis**.

## Indicative content
- **Basic programming practice:** variables, values, data types (int, float, string, Boolean), function calls, function creation, conditionals (if), iteration (loops).
- **Algorithmic problem solving:** using the above to solve problems; expressing algorithms.
- **More sophisticated practice:** recursive functions, error handling, data structures (arrays, associative arrays) and their use.
- **Essentials:** Boolean logic, distinguishing programming languages, classification of errors.
- **Professional tools:** version control, testing and documentation.
- **Pandas** for data analysis.

(p.1)

## Assessment
| Component | Type | Credits | LOs | What it is |
|---|---|---|---|---|
| **Tst** | Applied Core | 5 | 1, 2, 3 | A **1-hour online test** |
| **Cw** (CW2) | Applied Core | 10 | 1, 2, 3, 4 | Programming applied to a real-life case study (Pandas + Matplotlib sports-data analysis) |

- **Pass rules:** Tst ≥ 40% **and** Cw ≥ 40% **and** overall module mark ≥ 40% (p.3).
- Re-assessment: a new coursework and/or examination (p.3).
- Full coursework brief, marks and rules: [ude4070cm/assessments](assessments.md).

## Reading list (all "recommended"; the essential list is empty)
1. Lutz, M. (2013) *Learning Python*, 5th ed. O'Reilly. **A copy is provided in the Week 1 folder** (raw/ude4070cm/01-consolidating-python-advanced-syntax/learning-python-5th-edition.pdf.md, 1594 pages).
2. Downey, A. (2015) *Think Python*, 2nd ed. O'Reilly.
3. Shaw, Z. (2013) *Learn Python the Hard Way*. Addison-Wesley.
4. Dierbach, C. (2013) *Introduction to Programming Using Python: a computational problem-solving focus*. Wiley.
5. Loeliger, J. & McCullough, M. (2012) *Version Control with Git*, 2nd ed. O'Reilly.
6. Tucker, A. & Noonan, R. (2013) *Programming Languages: principles and paradigms*. McGraw Hill.

(p.3)

### Where the course topics are in *Learning Python* (5th ed.)
Mapped from the book's table of contents (book page numbers):

| Course topic | Book chapter(s) |
|---|---|
| How Python runs code (bytecode, PVM) | Ch 2 "How Python Runs Programs" (p.27), Ch 3 "How You Run Programs" (p.43) |
| Data types, numbers, strings, dynamic typing | Ch 4 (p.93), Ch 5 "Numeric Types" (p.133), Ch 6 "The Dynamic Typing Interlude" (p.175), Ch 7 "String Fundamentals" (p.189) |
| Lists, dicts, tuples, sets | Ch 8 "Lists and Dictionaries" (p.239), Ch 9 "Tuples, Files, and Everything Else" (p.275) |
| Assignment, expressions, print | Ch 10 (p.319), Ch 11 "Assignments, Expressions, and Prints" (p.339) |
| if / ternary expression | Ch 12 "if Tests and Syntax Rules" (p.371) |
| while / for loops | Ch 13 "while and for Loops" (p.387), Ch 14 "Iterations and Comprehensions" (p.415) |
| Docstrings / documentation | Ch 15 "The Documentation Interlude" (p.443) |
| Functions, scope (LEGB), arguments | Ch 16 "Function Basics" (p.473), Ch 17 "Scopes" (p.485), Ch 18 "Arguments" (p.523) |
| Recursion | Ch 19 "Advanced Function Topics" → "Recursive Functions" (p.555) |
| Error handling (exceptions) | Part VII, Ch 33–36 (p.1081 onward) |

(raw/ude4070cm/01-consolidating-python-advanced-syntax/learning-python-5th-edition.pdf.md, table of contents)

## Teaching team
- **Rathi Kumar** (d.kumar@udea.uz) is named as the CW2 assessment author (raw/.../ude4070cm-fbp-cw2.docx.md). The lecture slides do not name a lecturer (one slide uses "Rathi" as a sample variable value).

## Weeks
The LMS folder names are generic; the actual content of each folder is shown in the second column.

| Week | LMS folder title | What is actually inside | Page |
|---|---|---|---|
| 1 | Consolidating Python & Advanced Syntax | Lecture 1 (literals, variables, input, conversion, identifiers, expressions, f-strings); "Python Basics" class 1; "Python Fundamentals" class 2 (PEP 8, data types, LEGB, casting); 6 exercises incl. first Tkinter window | [ude4070cm/week-01-python-basics](week-01-python-basics.md), [ude4070cm/week-01-python-basics-part-2](week-01-python-basics-part-2.md) |
| 2 | Data Structures & Algorithmic Thinking | Lecture 2 Functions Part I; Lecture 3 Conditionals & Control Flow; electricity-bill and ATM exercises | [ude4070cm/week-02-functions-and-conditionals](week-02-functions-and-conditionals.md), [ude4070cm/week-02-functions-and-conditionals-part-2](week-02-functions-and-conditionals-part-2.md) |
| 3 | Recursion & Algorithmic Problem Solving | Lecture 4 Loops; "Thinking in Algorithms" deck (search, sort, recursion, greedy, DP, backtracking); data-usage, cinema, bubble-sort exercises | [ude4070cm/week-03-loops-and-algorithms](week-03-loops-and-algorithms.md), [ude4070cm/week-03-loops-and-algorithms-part-2](week-03-loops-and-algorithms-part-2.md), [ude4070cm/week-03-loops-and-algorithms-part-3](week-03-loops-and-algorithms-part-3.md) |
| 4 | Error Handling & Robust Programming | **Exercises only** (no slides): pizza, mini ATM, linear search, binary search, bubble sort, Tkinter linear-search app | [ude4070cm/week-04-searching-sorting-tkinter](week-04-searching-sorting-tkinter.md), [ude4070cm/week-04-searching-sorting-tkinter-part-2](week-04-searching-sorting-tkinter-part-2.md) |
| 5 | Boolean Logic & Programming Paradigms | **Exercises only**: binary search, descending bubble sort, selection sort | [ude4070cm/week-05-sorting-exercises](week-05-sorting-exercises.md) |

**Videos (not transcribed):** Mosh "Python for Beginners – Learn Coding with Python in 1 Hour" (Week 1); "Algorithmic thinking with Python module 1 part 1" (Week 3); "5 sorting algorithms every programmer should know" (Week 5).

Note: the descriptor lists Pandas, version control, error handling (try/except) and testing, but **none of the materials uploaded so far (weeks 1–5) teach Pandas, Matplotlib, Git or try/except**, even though CW2 needs Pandas, Matplotlib and exception handling.
