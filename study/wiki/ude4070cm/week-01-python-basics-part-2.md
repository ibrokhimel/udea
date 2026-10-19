---
title: "Week 1 (part 2): Exercises and Likely Test Points"
module: ude4070cm
week: 1
type: week
sources:
  - raw/ude4070cm/01-consolidating-python-advanced-syntax/excercise-1.docx.md
  - raw/ude4070cm/01-consolidating-python-advanced-syntax/excercise-2.docx.md
  - raw/ude4070cm/01-consolidating-python-advanced-syntax/excercise-3.docx.md
  - raw/ude4070cm/01-consolidating-python-advanced-syntax/excercise-4.docx.md
  - raw/ude4070cm/01-consolidating-python-advanced-syntax/excercise-5.docx.md
  - raw/ude4070cm/01-consolidating-python-advanced-syntax/excercise-6.docx.md
  - raw/ude4070cm/01-consolidating-python-advanced-syntax/lecture-1-python-basic-elements.pptx.md
---

# Week 1 (part 2): Exercises and Likely Test Points

Back to [ude4070cm/week-01-python-basics](week-01-python-basics.md) · Module: [ude4070cm/overview](overview.md) · Next: [ude4070cm/week-02-functions-and-conditionals](week-02-functions-and-conditionals.md)
*Paths: `raw/.../` = `raw/ude4070cm/01-consolidating-python-advanced-syntax/`. Files are spelled "excercise" in the source.*

All solutions below were run with `uv run python` (Python 3.14) using sample inputs piped in.

## Exercises in this week

### Exercise 1: Welcome message (raw/.../excercise-1.docx.md)
**Task:** ask for name, age and course; print a welcome with f-strings; extend it to compute the approximate birth year.
**Solution (from the answer in the file):**
```python
name = input("What is your name? ")
age = int(input("How old are you? "))
course = input("What is your course? ")

print(f"Hello {name}!")
print(f"You are {age} years old.")
print(f"Welcome to {course}!")

birth_year = 2026 - age
print(f"You were probably born in {birth_year}.")
```
Sample run (Ibo, 20, ITB) → `You were probably born in 2006.` Note `int()` is needed before `2026 - age`.

### Exercise 2: Shopping bill (raw/.../excercise-2.docx.md)
**Task:** Laptop $800, Mouse $25, Keyboard $40 in variables; total, 10% discount, final price; print all.
**Solution (from the file):**
```python
laptop = 800
mouse = 25
keyboard = 40

total = laptop + mouse + keyboard
discount = total * 0.10
final_price = total - discount

print(f"Laptop: ${laptop}")
print(f"Mouse: ${mouse}")
print(f"Keyboard: ${keyboard}")
print(f"Total: ${total}")
print(f"Discount: ${discount}")
print(f"Final Price: ${final_price}")
```
Output: Total $865, Discount $86.5, Final Price $778.5.

### Exercise 3: Celsius to Fahrenheit (raw/.../excercise-3.docx.md)
**Task:** read Celsius, apply `F = (C × 9/5) + 32`, display.
**Solution (from the file):**
```python
celsius = float(input("Enter temperature in Celsius: "))
fahrenheit = (celsius * 9 / 5) + 32
print(f"Temperature in Fahrenheit: {fahrenheit}°F")
```
Input 100 → `212.0°F`.

### Exercise 4: Two-number calculator (raw/.../excercise-4.docx.md)
**Task:** read two numbers; show +, −, ×, ÷.
**Solution (from the file):**
```python
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

addition = num1 + num2
subtraction = num1 - num2
multiplication = num1 * num2
division = num1 / num2

print(f"Addition: {addition}")
print(f"Subtraction: {subtraction}")
print(f"Multiplication: {multiplication}")
print(f"Division: {division}")
```
10 and 4 → 14.0, 6.0, 40.0, 2.5. (Dividing by 0 would crash with ZeroDivisionError; conditionals to guard this come in Week 2.)

### Exercise 5: Taxi fare (raw/.../excercise-5.docx.md)
**Task:** read distance in km, rate $2.50/km, show distance and fare.
**Solution (from the file):**
```python
distance = float(input("Enter distance in km: "))
rate = 2.5
fare = distance * rate
print(f"Distance: {distance} km")
print(f"Taxi fare: ${fare}")
```
12 km → `Taxi fare: $30.0`.

### Exercise 6: Tkinter welcome window (raw/.../excercise-6.docx.md)
**Task:** `import tkinter as tk`; window titled "My First GUI Application", 400×300, background lightgreen; Label "Welcome to Python GUI!" in Arial 22, blue text on white, packed with 30 px vertical padding; `mainloop()`.
**Solution.** The answer in the file uses *different* values (title "udea", 300×300, lightblue, "Welcome!", red on yellow, pady=50), so it doesn't match the task. Below is a version corrected to match the stated requirements:
```python
import tkinter as tk

window = tk.Tk()
window.title("My First GUI Application")
window.geometry("400x300")
window.configure(bg="lightgreen")

message = tk.Label(
    window,
    text="Welcome to Python GUI!",
    font=("Arial", 22),
    fg="blue",
    bg="white",
)
message.pack(pady=30)

window.mainloop()
```
Tkinter vocabulary used: `tk.Tk()` creates the main window; `.title()`, `.geometry("WxH")`, `.configure(bg=...)`; `tk.Label(parent, text=, font=(family, size), fg=, bg=)`; `.pack(pady=...)` places a widget; `mainloop()` keeps the window open and responding. (Verified: the window builds with the right title and 400x300 size.)

### In-lecture exercises (raw/.../lecture-1-python-basic-elements.pptx.md slides 15, 24, 27). Model solution (not from course), except the receipt, which is on the slide
```python
# Tiny Number Doubler (slide 15)
value = float(input("Enter a number: "))
doubled = value * 2
print(f"Double of {value} is {doubled}")

# Celsius -> Fahrenheit (slide 24) + stretch goal
celsius = float(input("C: "))
fahrenheit = celsius * 9 / 5 + 32
print(f"{celsius:.1f}C is {fahrenheit:.1f}F")
if fahrenheit < 32:
    print("It's freezing!")

# Mini receipt (slide 27)
item = input("Item: ")
price = float(input("Price: "))
total = price * 1.08
print(f"{item}: ${total:.2f}")

# Operators (slide 21)
x, y = 6, 2
print(x - y, x / y, x // y, x * y, x ** y, x % y, abs(-x))
# swap (slide 16)
x, y = y, x
print(x, y)
```
Sample run (4.5, 100, Coffee, 4.50): `Double of 4.5 is 9.0`, `100.0C is 212.0F`, `Coffee: $4.86`, then `4 3.0 3 12 36 0 6` and `2 6`.

## Likely test points
- What `input()` returns (**always str**) and how to convert it (`int(input())`, `float(input())`).
- Predict output: `a = 5; b = a; a = 9; print(b)` → **5**.
- Operator results: `7 / 2` = 3.5, `7 // 2` = 3, `7 % 2` = 1, `2 ** 3` = 8; `/` always gives a float.
- `"5" + "7"` → `'57'`; `"3" + 4` → **TypeError**; `2 + 3.4` → 5.4 (implicit conversion).
- `int(99.99)` → 99 (truncation); `int("twenty")` → **ValueError**; `bool("")`, `bool(0)` → False.
- Valid vs invalid identifiers (`2total`, `my-value`, `class` are invalid); case-sensitivity.
- Mutable (list, set, dict) vs immutable (int, float, bool, str, tuple); list `[]` vs tuple `()`.
- Indexing: `"Python"[-1]` → `'n'`.
- LEGB order and that the search stops at the first match; `global` / `nonlocal`.
- PEP 8: snake_case variables/functions, PascalCase classes, 4-space indent.
- Source → bytecode → PVM; Python's language categories.
- f-string syntax and `:.2f`.
- Swapping with `x, y = y, x`.
