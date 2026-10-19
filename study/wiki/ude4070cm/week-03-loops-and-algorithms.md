---
title: "Week 3: Loops and Algorithmic Thinking"
module: ude4070cm
week: 3
type: week
sources:
  - raw/ude4070cm/03-recursion-algorithmic-problem-solving/lecture-4-loops.pptx.md
  - raw/ude4070cm/03-recursion-algorithmic-problem-solving/algorithms-in-python.pptx.md
  - raw/ude4070cm/03-recursion-algorithmic-problem-solving/algorithmic-thinking-with-python-module---1-part---1-b-tech-0.mp4.md
  - raw/ude4070cm/01-consolidating-python-advanced-syntax/learning-python-5th-edition.pdf.md
---

# Week 3: Loops and Algorithmic Thinking

Module: [ude4070cm/overview](overview.md) · Previous: [ude4070cm/week-02-functions-and-conditionals-part-2](week-02-functions-and-conditionals-part-2.md) · Continued: [ude4070cm/week-03-loops-and-algorithms-part-2](week-03-loops-and-algorithms-part-2.md) (algorithm families), [ude4070cm/week-03-loops-and-algorithms-part-3](week-03-loops-and-algorithms-part-3.md) (exercises, test points)

LMS folder: "03 Recursion & Algorithmic Problem Solving". Contains **Lecture 4 "Loops"** (L4) and the deck **"Thinking in Algorithms"** (ALG). Video: "Algorithmic thinking with Python module 1 part 1" (not transcribed).
*Paths: `raw/.../` = `raw/ude4070cm/03-recursion-algorithmic-problem-solving/`.*
**Book:** *Learning Python* 5e Ch 13 "while and for Loops", Ch 14 "Iterations and Comprehensions", Ch 19 "Recursive Functions" (raw/ude4070cm/01-consolidating-python-advanced-syntax/learning-python-5th-edition.pdf.md, contents).

## Part A: Loops (L4)

### 1. The while loop (raw/.../lecture-4-loops.pptx.md slides 5–8)
`while condition:` repeats its body **as long as the condition is True**; the condition is re-checked before every pass. Something inside must eventually make it False, or you get an **infinite loop** (stop it with Ctrl+C).
```python
count = 0
while count < 3:
    print(f"Lap {count}")
    count = count + 1        # forgetting this line = infinite loop

n = 5
while n > 0:                 # quick check: prints 5 3 1
    print(n)
    n = n - 2
```

### 2. The for loop and range() (slides 9–11)
Use `for` when you **know how many times** to repeat or are walking through a collection; use `while` when you repeat **until a condition changes** (e.g. `while user_input != "quit":`).

| Call | Produces |
|---|---|
| `range(5)` | 0, 1, 2, 3, 4 |
| `range(2, 6)` | 2, 3, 4, 5 |
| `range(0, 10, 2)` | 0, 2, 4, 6, 8 |
| `range(5, 0, -1)` | 5, 4, 3, 2, 1 |

**The stop value is never included**: `range(5)` ends at 4. To include `n` use `range(1, n + 1)`.

### 3. Looping over strings and lists; enumerate() (slides 13–14)
```python
for letter in "cat":
    print(letter)                  # c a t (one per line)

colors = ["red", "blue"]
for i, color in enumerate(colors): # index and value together (modern style)
    print(i, color)                # 0 red / 1 blue
```
Older style `for i in range(len(colors)): print(i, colors[i])` works but is clunkier.

### 4. The accumulator pattern (slides 15–17)
**Initialise before the loop, update inside it.** Works for sums, counts, products, building strings. `total += n` is shorthand for `total = total + n`.
```python
total = 0
for n in range(1, 5):
    total = total + n
print(total)                       # 10  (1+2+3+4)

count = 0
for n in [4, 8, 15, 16]:
    if n > 10:
        count += 1
print(count)                       # 2
```

### 5. break and continue (slides 18–19)
- `break` **exits the loop immediately**.
- `continue` **skips the rest of this pass** and goes to the next one.
```python
for n in range(10):
    if n == 5:
        break
    print(n)                       # 0 1 2 3 4

for n in range(5):
    if n == 2:
        continue
    print(n)                       # 0 1 3 4
```

### 6. Nested loops; loops + conditionals (slides 20–22)
The inner loop runs **completely for every pass** of the outer loop: `for i in range(4): for j in range(3):` runs the body **4 × 3 = 12** times.
```python
numbers = [4, 15, 8, 23, 42, 7]
evens = []
for n in numbers:
    if n % 2 == 0:
        evens.append(n)
print(evens)                       # [4, 8, 42]

evens = [n for n in numbers if n % 2 == 0]   # list comprehension (preview, slide 24)
```

### Loop pitfalls (slide 23)
- **Off-by-one**: `range(5)` stops before 5.
- **Forgetting to update** the while-condition variable → infinite loop.
- **Wrong indentation**: a line outside the loop body runs only once, after the loop.
- Mixing up inner and outer ranges in nested loops.

## Part B: Algorithm fundamentals (ALG slides 1–11)

### 7. What an algorithm is (raw/.../algorithms-in-python.pptx.md slides 3–5)
An **algorithm** is a **finite, step-by-step set of instructions** that solves a problem: **Input → Process → Output** (recipe analogy: ingredients → steps → dish). Everyday examples: maps (shortest path), search engines (searching), playlists (sorting), shopping (recommendation).

Five properties of a good algorithm:
| Property | Meaning | Fails it |
|---|---|---|
| Input | zero or more clearly defined inputs | |
| Output | at least one result | |
| **Definiteness** | every step precise, unambiguous | "make the result taste good" |
| **Finiteness** | finishes after a limited number of steps | "keep adding 1 forever" |
| Effectiveness | each step simple enough to actually do | |

### 8. Thinking like a designer (slides 6–7)
Four habits (computational thinking), with the example "find the tallest student":
1. **Decomposition**: break into smaller pieces (check students one at a time).
2. **Pattern recognition**: spot repeated steps (each check: taller than best so far?).
3. **Abstraction**: ignore irrelevant details (only heights matter).
4. **Algorithm design**: write clear ordered steps.

5-step problem-solving approach: **Understand → Plan (pseudocode) → Code → Test (normal, edge, empty cases) → Improve.** "If you cannot explain the steps in plain words, you are not ready to write the code yet."

### 9. Representing algorithms (slides 8–10)
The same algorithm can be written in **plain English**, **pseudocode** (structured, language-free: `INPUT n`, `IF n MOD 2 = 0 THEN PRINT "Even" ELSE PRINT "Odd"`), **Python**, or a **flowchart**.

Flowchart symbols (slide 9):
| Symbol | Use |
|---|---|
| Oval (terminator) | Start / End |
| Parallelogram | Input / Output |
| Rectangle | Process (calculation/action) |
| Diamond | Decision (yes/no question) |
| Arrow | Order of steps |

Pseudocode → Python, find the largest number (slide 10):
```python
def find_max(numbers):
    largest = numbers[0]          # SET largest = first number
    for n in numbers:             # FOR each number n IN list
        if n > largest:           #   IF n > largest
            largest = n           #     SET largest = n
    return largest                # RETURN largest

print(find_max([4, 9, 2, 7]))     # 9  (largest changes only at n = 9)
```
Every algorithm uses six tools: variables, conditions, loops, functions, lists, operators (`7 // 2` → 3, `7 % 2` → 1) (slide 11).

**Note:** the extracted deck jumps from slide 11 to the "8 algorithm families" slide (numbered 15). The "Efficiency" section (time complexity and Big O, slides 12–14 in the roadmap) is **missing from the source file**. The Big O values shown later on each algorithm slide are kept in part 2.
