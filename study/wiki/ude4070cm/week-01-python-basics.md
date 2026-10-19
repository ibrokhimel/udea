---
title: "Week 1: Python Basics (Literals, Variables, Types, PEP 8, Scope)"
module: ude4070cm
week: 1
type: week
sources:
  - raw/ude4070cm/01-consolidating-python-advanced-syntax/lecture-1-python-basic-elements.pptx.md
  - raw/ude4070cm/01-consolidating-python-advanced-syntax/python-basics.pptx.md
  - raw/ude4070cm/01-consolidating-python-advanced-syntax/python-fundamentals.pptx.md
  - raw/ude4070cm/01-consolidating-python-advanced-syntax/learning-python-5th-edition.pdf.md
  - raw/ude4070cm/01-consolidating-python-advanced-syntax/-s24l--python-for-beginners---learn-coding-with-python-in-1-hour---programming-with-mosh--1080p-h264-.mp4.md
---

# Week 1: Python Basics

Module: [ude4070cm/overview](overview.md) · Continued in [ude4070cm/week-01-python-basics-part-2](week-01-python-basics-part-2.md) (exercises, test points) · Next: [ude4070cm/week-02-functions-and-conditionals](week-02-functions-and-conditionals.md)

LMS folder: "01 Consolidating Python & Advanced Syntax". Three slide decks: **Lecture 1 "Basic Elements of Python Programs"** (L1), **"Python Basics" class 1** (PB), **"Python Fundamentals" class 2** (PF). Video: Mosh "Python for Beginners in 1 hour" (not transcribed).
*Paths: `raw/.../` = `raw/ude4070cm/01-consolidating-python-advanced-syntax/`.*
**Book:** *Learning Python* 5e Ch 2–3 (running Python), Ch 4–7 (types, numbers, dynamic typing, strings), Ch 8–9 (lists, dicts, tuples), Ch 11 (assignment/print), Ch 17 (scopes) (raw/.../learning-python-5th-edition.pdf.md, contents).

## 1. Big picture (PB)
- **Coding** = writing instructions in a language. **Programming** = the whole process: planning, problem-solving, designing, coding, testing, debugging, maintaining. Example: deciding what a calculator app needs is programming; writing its Python is coding (raw/.../python-basics.pptx.md slide 2).
- **How Python runs:** source code (`.py`) → **compiled** once to **bytecode** (`.pyc`) → the **Python Virtual Machine (PVM)** interprets the bytecode into machine instructions the CPU runs, every time the program executes (slide 3).
- **Language categories:** low-level (machine/assembly), high-level, procedural, object-oriented, functional, scripting, declarative (SQL, HTML, Prolog). **Python is high-level, OO, procedural, functional and scripting at once** (slide 5).
- Library vs framework: Python = language; **Django/Flask** = frameworks; **Pandas/NumPy** = libraries. GUI: **Tkinter**, PyQt, Kivy; testing: PyTest, Selenium (slide 6).
- **Open source** = source code publicly available to view, use, modify and share under its licence (slide 9).
- Install: download from python.org, tick **"Add Python to PATH"**, verify with `python --version` (slide 10).
- Running a saved script: a **module** is a plain-text `.py` file; run with `python filename.py`. Editors: VS Code (recommended), Colab/Jupyter, Replit/Trinket, IDLE (raw/.../lecture-1-python-basic-elements.pptx.md slides 25–26).

## 2. Literals and variables (L1 slides 4–10)
- A **literal** is a value written directly in code: `"Hello"` (str), `3` (int), `2.3` (float).
- **Assignment** uses `=`: `x = 2`. It is a *variable* (not a constant) because it can be re-assigned.
- Real model: a variable is a **name that refers (points) to a value** in memory, not a box. Re-assigning points the name at a new value.
- **Garbage collection:** when no name refers to a value any more, Python frees it automatically.

```python
a = 5
b = a      # b refers to the same 5
a = 9      # a now points somewhere else
print(b)   # 5   (quick check on L1 slide 10)
```

## 3. Input and type conversion (L1 slides 11–14, 23; PF slides 15, 24)
- `variable = input(prompt)` pauses, shows the prompt, returns what the user typed.
- **`input()` always returns a string**, even if the user types `3`.
- Convert with `int()`, `float()`, `str()`. Modern rule: **avoid `eval(input(...))`**: it runs whatever the user types as code (security risk). Use `int()`/`float()` (or `ast.literal_eval()`).

```python
num1 = "10"; num2 = "20"           # what input() would give you
print(num1 + num2)                 # 1020  (string concatenation!)
print(int(num1) + int(num2))       # 30    (real addition)
print(float(10), str(10), int("20"), int(30.0))   # 10.0 10 20 30
```

| From → To | Example |
|---|---|
| int → str | `str(10)` → `'10'` |
| int → float | `float(10)` → `10.0` |
| float → int | `int(99.99)` → `99` (**truncates, does not round**) |
| str → int / float | `int('20')` → `20`, `float('20')` → `20.0` |
| anything → bool | `bool(0)`, `bool("")` → False; `bool(1)`, `bool("Hi")` → True |

- `int("twenty")` raises **ValueError** (PF slide 24).
- **Implicit conversion** happens only between numbers: `int + float → float` (`2 + 3.4` → `5.4`). `"3" + 4` → **TypeError** (L1 slide 23).
- Casting functions: `int() float() str() bool() list() tuple() set()` (PF slide 24).

## 4. Simultaneous assignment and swapping (L1 slide 16)
```python
x, y = 2, 3
x, y = y, x        # Pythonic swap, no temp variable
print(x, y)        # 3 2
```

## 5. Identifiers (names) (L1 slides 17–19; PF slide 16)
Rules:
- Must **start with a letter or underscore**; then letters, digits, underscores.
- **Cannot start with a digit**, contain spaces, or contain `-`.
- **Case-sensitive**: `name`, `Name`, `NAME` are three different variables.
- Cannot be a **keyword**: `False None True and as async await break class continue def del elif else except finally for from global if import in is lambda nonlocal not or pass raise return try while with yield`.

| Name | Valid? |
|---|---|
| `total_2`, `_hidden`, `myValue`, `student1` | Valid |
| `2total`, `1student` | Invalid (starts with digit) → `SyntaxError` |
| `my-value`, `student-name` | Invalid (hyphen) |
| `class` | Invalid (keyword) |

- **Constants:** Python has no constant keyword; UPPERCASE names (`PI = 3.14159`, `MAX_STUDENTS = 50`) signal "don't change" by convention only.

## 6. Expressions and operators (L1 slides 20–21)
An **expression** combines literals, variables and operators to produce a value. `+` adds numbers but **concatenates** strings (`"5" + "7"` → `'57'`).

| Op | Meaning | `6 ? 2` |
|---|---|---|
| `+ - *` | add, subtract, multiply | 8, 4, 12 |
| `/` | true division (**always float**) | 3.0 |
| `//` | floor (integer) division | 3 |
| `%` | remainder (modulo) | 0 |
| `**` | power | 36 |
| `abs()` | absolute value | `abs(-6)` = 6 |

```python
print(9 / 5 * 27 + 32)    # 80.6
print(9 // 5 * 27 + 32)   # 59
```

## 7. f-strings (L1 slide 22, 27)
Put expressions inside `{}` in a string prefixed with `f`; no `str()` needed. `:.2f` formats to 2 decimals.
```python
name = "Mo"; age = 21
print(f"{name} is {age}")            # Mo is 21
total = 4.50 * 1.08
print(f"Coffee: ${total:.2f}")       # Coffee: $4.86
```

## 8. PEP 8 style guide (PF slides 2–5)
**PEP 8 = Python Enhancement Proposal 8**, the official style guide. It doesn't change how Python works; it makes code readable, consistent, maintainable.

| Rule | Convention | Example |
|---|---|---|
| Variables, functions | `snake_case` | `student_name`, `calculate_total()` |
| Classes | `PascalCase` | `StudentRecord` |
| Indentation | **4 spaces** | |
| Operators | spaces around | `total = price * quantity` |
| Imports | at the top | `import math` |
| Blank lines | between functions/classes | |
| Comments | explain why/what; `# Capital, space` | `# Add one to counter` |
| Long lines | break them | |

## 9. Data types (PF slides 7–14)
Python uses **dynamic typing**: no type declarations (`age = 35`, not Java's `int age = 35;`); the type is decided at runtime and a name can later refer to a different type. Check with `type()`.

| Type | Python | Example | Mutable? |
|---|---|---|---|
| Integer | `int` | `25` | no |
| Float | `float` | `25.5` | no |
| Complex | `complex` | `3 + 4j` (`.real`, `.imag`) | no |
| String | `str` | `"Hello"` | no |
| Boolean | `bool` | `True` | no |
| List | `list` | `[10, 20, 30]` (ordered) | **yes** |
| Tuple | `tuple` | `(10, 20, 30)` (ordered) | no |
| Set | `set` | `{10, 20, 30}` (unique, unordered) | **yes** |
| Dictionary | `dict` | `{"name": "John"}` (key–value) | **yes** |
| None | `NoneType` | `None` (absence of a value) | – |

```python
name = "Python"
print(name[0], name[5], name[-1])   # P n n   (negative index counts from end)
marks = [80, 75, 90]; marks[1] = 85 # lists can change -> [80, 85, 90]
coords = (10, 20)                   # coords[0] = 50 would raise TypeError
print({10, 20, 30, 20, 10})         # {10, 20, 30}  duplicates removed
student = {"name": "John", "age": 20}
print(student["name"])              # John
print(type(3 + 4j), isinstance(25, int), isinstance(25, str))  # <class 'complex'> True False
```
- `type(x)` returns the type object; `isinstance(x, int)` returns True/False (PF slide 23).

## 10. Scope and the LEGB rule (PF slides 17–21)
When Python meets a name it searches **L**ocal → **E**nclosing → **G**lobal → **B**uilt-in and **stops at the first match**. LEGB is about **where a name can be accessed (scope)**, not data types.
```python
x = "Global"
def outer():
    x = "Enclosing"
    def inner():
        x = "Local"
        print(x)
    inner()
outer()            # Local  (remove each level to see Enclosing, then Global)

count = 10
def change_count():
    global count   # modify a global from inside a function
    count = 20
change_count(); print(count)   # 20
```
`nonlocal` does the same for a variable in an **enclosing** function. `len()` is found in the **built-in** scope.

## Common mistakes (from the slides)
- Forgetting `input()` returns text → `"10" + "20"` gives `1020`; `"3" + 4` → TypeError.
- Thinking `int(99.99)` rounds (it gives 99).
- Names starting with a digit, containing `-`, or using a keyword.
- `x` vs `X`: different variables.
- Inconsistent indentation (use 4 spaces).
- Using `eval(input())`.
