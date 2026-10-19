---
title: "Week 5: Define upgrade path, algorithms, pseudocode and test cases"
module: ude4039cm
week: 5
type: week
sources:
  - raw/ude4039cm/05-define-upgrade-path-and-requirements/algorithm-and-pseudocode.docx.md
---

# Week 5: Algorithm design and pseudocode

LMS folder: "Define upgrade path and requirements". One task sheet: **ITB Project 1 – Week 5 Task: Algorithm Design and Pseudocode**. All facts: (raw/ude4039cm/05-define-upgrade-path-and-requirements/algorithm-and-pseudocode.docx.md)

## Overview
Based on your research into existing mobile devices, **design algorithms and write pseudocode for multiple features of your proposed mobile device**. The device is an initial concept that may be developed further in **ITB Project 2 next semester**. You work **independently**, keep **evidence of progress**, and present at the **weekly mini viva voce**.

## Key concepts
- **Algorithm:** a step-by-step, ordered set of instructions that solves a problem. It has a clear start and end, inputs, processing, decisions and outputs.
- **Pseudocode:** an algorithm written in structured, code-like English with keywords (BEGIN, INPUT, IF, ELSE, WHILE, DISPLAY, END). It is **independent of any programming language**.
- **Test case:** an input or scenario plus its expected output, with an explanation. Cover **normal operation, alternative conditions and invalid inputs**.
- **Validation:** checking that an input is within the allowed range before using it (e.g. a battery level of 0–100).

## The five tasks
1. **Identify the proposed features.** For each feature: name; purpose and functionality; intended users and benefits; a brief justification from your research into existing devices.
2. **Develop algorithms.** Each must: clearly mark its beginning and end; specify the inputs; describe the processing steps; include decisions and conditions where needed; specify the outputs; consider invalid inputs and exceptional situations.
3. **Write pseudocode.** Convert each algorithm into structured pseudocode using BEGIN, INPUT, IF, ELSE, WHILE, DISPLAY, END, etc. It must follow the algorithm, be logically organised, and not depend on any language.
4. **Test the logic.** **At least three test cases per algorithm**, each with the input/scenario, expected output, and an explanation.
5. **Keep a project log** recording: the features selected and why; the algorithms and pseudocode developed; changes made after testing or supervisor feedback; problems and how you solved them; progress this week.

## Worked example from the sheet: Smart Battery Management
Purpose: monitor the battery level and display a helpful message. (Use it as a format reference only; **do not copy it as your own feature**.)

**Algorithm: Check Battery Level**
1. Start.
2. Input the current battery percentage.
3. Check whether it is less than 0 or greater than 100.
4. If invalid, display an invalid battery level message.
5. Otherwise, check whether it is below 20.
6. If below 20, display a low battery warning.
7. Otherwise, display that the battery level is normal.
8. Stop.

**Pseudocode**
```
BEGIN
INPUT battery_percentage
IF battery_percentage < 0 OR battery_percentage > 100 THEN
    DISPLAY "Invalid battery level"
ELSE IF battery_percentage < 20 THEN
    DISPLAY "Low battery warning"
ELSE
    DISPLAY "Battery level is normal"
END IF
END
```

**Test cases**
| Test | Input | Expected output | Why |
|---|---|---|---|
| 1 | 15 | Low battery warning | Valid, below 20 (alternative condition) |
| 2 | 75 | Battery level is normal | Valid, 20 or above (normal) |
| 3 | 120 | Invalid battery level | Outside 0–100 (invalid input) |

(The "Why" column is our explanation; the sheet's table gives only the input and expected output.)

Notice the order of the checks: validity is tested **first**, so an invalid value such as 120 or -5 never reaches the "low battery" check. Boundary values worth testing yourself: 0, 19, 20, 100, -1, 101. This is a suggestion, not from the sheet.

### Same logic in Python (for practice towards CW1 Task 5)
The sheet gives no Python code. This is a direct translation of the pseudocode above:
```python
battery_percentage = float(input("Battery %: "))
if battery_percentage < 0 or battery_percentage > 100:
    print("Invalid battery level")
elif battery_percentage < 20:
    print("Low battery warning")
else:
    print("Battery level is normal")
```
(CW1 also wants error handling. For example, wrap the `float(...)` in `try/except ValueError` for non-numeric input; see [ude4039cm/assessments](assessments.md).)

## Weekly mini viva voce
Every student presents to the supervisor and must be ready to:
- explain the proposed device and its features;
- justify the feature choices with research findings;
- explain the logic of each algorithm;
- walk through the pseudocode and explain important statements;
- show how the algorithms handle the different test cases;
- answer questions about inputs, outputs, decisions and conditions;
- explain any changes made after feedback.

You must explain your work **independently**. Mini-vivas are formative; see CW2 in [ude4039cm/assessments](assessments.md).

## Week 5 deliverables
1. A list of selected features for your proposed device.
2. A step-by-step algorithm for each feature.
3. Matching pseudocode for each algorithm.
4. At least three test cases per algorithm.
5. An updated project log.
6. Evidence of mini-viva participation and the feedback received.

## Exercises in this week
- Tasks 1–5 above, for **multiple** features of your own proposed device (not the battery example).

## Likely exam/quiz points
- Algorithm vs pseudocode vs program; pseudocode is language-independent.
- Pseudocode keywords: BEGIN, INPUT, IF/ELSE (ELSE IF, END IF), WHILE, DISPLAY, END.
- Required parts of an algorithm: start/end, inputs, processing, decisions, outputs, invalid inputs.
- Minimum of 3 test cases per algorithm covering normal, alternative and invalid cases.
- Trace the battery example: 15 gives low, 75 gives normal, 120 gives invalid.
- What goes in the project log.
