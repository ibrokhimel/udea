---
title: "Week 2: Functions and Conditionals"
module: ude4070cm
week: 2
type: week
sources:
  - raw/ude4070cm/02-data-structures-algorithmic-thinking/lecture-2-functions-part-i.pptx.md
  - raw/ude4070cm/02-data-structures-algorithmic-thinking/lecture-3-conditionals-control-flow.pptx.md
  - raw/ude4070cm/01-consolidating-python-advanced-syntax/learning-python-5th-edition.pdf.md
---

# Week 2: Functions and Conditionals

Module: [ude4070cm/overview](overview.md) · Previous: [ude4070cm/week-01-python-basics](week-01-python-basics.md) · Continued in [ude4070cm/week-02-functions-and-conditionals-part-2](week-02-functions-and-conditionals-part-2.md) (exercises, test points)

LMS folder: "02 Data Structures & Algorithmic Thinking", but the content is **Lecture 2 "Functions – Part I"** (L2) and **Lecture 3 "Conditionals & Control Flow"** (L3).
*Paths: `raw/.../` = `raw/ude4070cm/02-data-structures-algorithmic-thinking/`.*
**Book:** *Learning Python* 5e Ch 12 "if Tests and Syntax Rules" (incl. ternary), Ch 15 "Documentation Interlude" (docstrings), Ch 16 "Function Basics", Ch 17 "Scopes", Ch 18 "Arguments" (raw/ude4070cm/01-consolidating-python-advanced-syntax/learning-python-5th-edition.pdf.md, contents).

## Part A: Functions (L2)

### 1. Why functions
Copy-pasting the same code is repetitive and hard to change. A function lets you **write logic once and reuse it**: reusability, readability, easier maintenance (raw/.../lecture-2-functions-part-i.pptx.md slides 3–4).

### 2. Defining and calling (slides 5–6)
- Syntax: `def name(parameters):` then an **indented body**. `def` keyword, name, parentheses, **colon**.
- **Defining does not run it**; it only "teaches Python the recipe". It runs when **called**: `name(arguments)`.

### 3. Parameters vs arguments (slides 8–10, 18)
- **Parameter** = placeholder name in the definition. **Argument** = actual value passed in the call.
- Positional arguments are matched **left to right; order matters**: `power(2, 5)` → 32, `power(5, 2)` → 25.
- **Keyword arguments** name the parameter: any order; positional ones must come first.

```python
def introduce(name, age, city):
    print(f"{name}, {age}, {city}")

introduce("Malika", 20, "Tashkent")
introduce(city="Samarkand", name="Otabek", age=19)   # Otabek, 19, Samarkand
```

### 4. `return` vs `print` (slides 11–12)
- `print()` **shows** a value; it doesn't give it back to your code.
- `return` **sends a value back** to the caller so it can be stored or reused.
- A function **with no `return` gives back `None`**.

```python
def add_print(a, b):
    print(a + b)

def add_return(a, b):
    return a + b

x = add_print(2, 3)      # prints 5
print(x)                 # None
y = add_return(2, 3)
print(add_return(y, 10)) # 15
```
Rule of thumb: `return` when you need the value again; `print()` only for final display.

### 5. Local scope (slides 14–16)
Variables created inside a function (including parameters) exist **only while it runs**. Using them outside → `NameError: name 'result' is not defined`. Each call gets its own private workspace, separate from the global scope.

### 6. Default values, docstrings, composition (slides 17, 20–22)
```python
def greet(name, greeting="Hello"):     # default parameter value
    print(f"{greeting}, {name}!")

greet("Aziz")             # Hello, Aziz!
greet("Aziz", "Salom")    # Salom, Aziz!

def square(n):
    """Return n squared."""            # docstring: first line, triple quotes
    return n * n

def sum_of_squares(a, b):              # a function calling a function = decomposition
    return square(a) + square(b)

def min_max(numbers):
    return min(numbers), max(numbers)  # several values -> a tuple

lowest, highest = min_max([4, 9, 1, 7])
print(sum_of_squares(3, 4), lowest, highest)   # 25 1 9
```
- `help(function_name)` shows the docstring.
- **Decomposition** = breaking a big problem into small reusable functions.

### Function pitfalls (slide 24)
Forgetting `return` (caller gets `None`); confusing print and return; using a local variable outside its function; wrong positional argument order.

## Part B: Conditionals and control flow (L3)

### 7. Boolean expressions and comparisons (raw/.../lecture-3-conditionals-control-flow.pptx.md slides 4–6)
A **boolean expression** evaluates to exactly `True` or `False` (type `bool`).

| Op | Meaning | Op | Meaning |
|---|---|---|---|
| `==` | equal | `!=` | not equal |
| `>` `<` | greater / less | `>=` `<=` | greater-or-equal / less-or-equal |
| `is` | same object identity | `in` | membership (`3 in [1, 2, 3]` → True) |

**`=` assigns, `==` compares.** `if x = 5:` is a **SyntaxError** in Python.

### 8. if, if/else, if/elif/else (slides 7–13)
- `if condition:` + indented block runs only when True; otherwise skipped. **Colon and indentation are required.**
- Separate `if`s are each checked **independently**.
- `else` runs when the `if` is False; exactly one branch runs.
- `elif` ("else if"): checked **top to bottom; the first True branch runs, the rest are skipped**. **Order matters**: test `>= 90` before `>= 80`.

```python
def letter_grade(score):
    """Convert a numeric score to a letter grade."""
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    else:
        return "F"

print(letter_grade(82))   # B
```

### 9. Nested conditions (slides 14–15)
An `if` inside another `if`/`else`; useful when the second decision only makes sense after the first. Indentation decides which block a line belongs to. Often can be flattened with `and`.
```python
age, has_id = 20, True
if age >= 18:
    if has_id:
        print("Entry allowed")
    else:
        print("Need ID")
else:
    print("Too young")
```

### 10. Logical operators and short-circuiting (slides 16–18)
- `and`: True only if **both** are True. `or`: True if **at least one** is True. `not`: flips.

| A | B | A and B | A or B |
|---|---|---|---|
| True | True | True | True |
| True | False | False | True |
| False | True | False | True |
| False | False | False | False |

- **Short-circuit evaluation:** `and` stops if the first part is False; `or` stops if the first part is True. So `x != 0 and 100 / x > 1` never divides by zero.

### 11. Truthy/falsy, ternary, guard clauses (slides 20, 23–24)
- **Falsy:** `0`, `0.0`, `""`, `[]`, `None`. Everything else is **truthy**. Pythonic: `if name:` instead of `if name != "":`.
- **Conditional (ternary) expression:** `value_if_true if condition else value_if_false`; it's an *expression*, producing a value.
- **Guard clause:** handle the invalid/edge case first and `return` early; keeps main logic un-nested.

```python
age = 15
status = "adult" if age >= 18 else "minor"
print(status, bool([]), bool([1]), bool(0))   # minor False True False

def safe_divide(a, b):
    if b == 0:            # guard clause
        return None
    return a / b

print(safe_divide(10, 2), safe_divide(1, 0))  # 5.0 None
```

### Conditional pitfalls (slides 21–22, 27)
- `=` vs `==` (Python raises SyntaxError).
- **IndentationError** from mixing tabs/spaces or unexpected indent.
- Wrong order in `elif` chains (`>= 70` first would give everyone ≥ 70 a C).
