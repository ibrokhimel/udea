---
title: "Week 2 (part 2): Exercises and Likely Test Points"
module: ude4070cm
week: 2
type: week
sources:
  - raw/ude4070cm/02-data-structures-algorithmic-thinking/exercise-1.docx.md
  - raw/ude4070cm/02-data-structures-algorithmic-thinking/exercise-3.docx.md
  - raw/ude4070cm/02-data-structures-algorithmic-thinking/lecture-2-functions-part-i.pptx.md
  - raw/ude4070cm/02-data-structures-algorithmic-thinking/lecture-3-conditionals-control-flow.pptx.md
---

# Week 2 (part 2): Exercises and Likely Test Points

Back to [ude4070cm/week-02-functions-and-conditionals](week-02-functions-and-conditionals.md) · Module: [ude4070cm/overview](overview.md) · Next: [ude4070cm/week-03-loops-and-algorithms](week-03-loops-and-algorithms.md)
*Paths: `raw/.../` = `raw/ude4070cm/02-data-structures-algorithmic-thinking/`. No answer files were provided this week (there is no exercise-2 in the folder), so all solutions are labelled model solutions. Each was run with `uv run python` and piped sample input.*

## Exercises in this week

### Exercise 1: Electricity bill calculator (raw/.../exercise-1.docx.md)
**Task:** write `eb_bill(units)` using if/elif/else. Tariff: first 100 units ₹2/unit; 101–200 ₹3/unit; above 200 ₹5/unit (slab-based: 250 units = 100×2 + 100×3 + 50×5 = ₹750). Ask for units, return the bill, print `EB bill is: ₹750`. Also: Part A algorithm, Part B flowchart, Part D test table, and a **challenge**: 0 or negative units → `Invalid units!`.

**Part A algorithm (model):** 1 Start → 2 Input units → 3 If units ≤ 0 print "Invalid units!" and stop → 4 If units ≤ 100, bill = units×2 → 5 Else if units ≤ 200, bill = 200 + (units−100)×3 → 6 Else bill = 200 + 300 + (units−200)×5 → 7 Display bill → 8 Stop.
**Part B flowchart:** oval Start → parallelogram "Input units" → process "call eb_bill" → diamonds "units ≤ 100?" / "units ≤ 200?" → process boxes for each calculation → "return bill" → parallelogram "Display bill" → oval End.

**Part C program. Model solution (not from course):**
```python
def eb_bill(units):
    """Return the electricity bill for the given number of units."""
    if units <= 100:
        bill = units * 2
    elif units <= 200:
        bill = 100 * 2 + (units - 100) * 3
    else:
        bill = 100 * 2 + 100 * 3 + (units - 200) * 5
    return bill


units = int(input("Enter the units used last month: "))

if units <= 0:
    print("Invalid units!")          # challenge
else:
    print(f"EB bill is: ₹{eb_bill(units)}")
```
**Part D tests (all pass):**
```python
def eb_bill(units):
    if units <= 100:
        return units * 2
    elif units <= 200:
        return 100 * 2 + (units - 100) * 3
    return 100 * 2 + 100 * 3 + (units - 200) * 5

for u, expected in [(50, 100), (100, 200), (150, 350), (200, 500), (250, 750), (350, 1250)]:
    assert eb_bill(u) == expected
print("all eb_bill tests passed")
```

### Exercise 3: Simple ATM with functions (raw/.../exercise-3.docx.md)
**Task:** initial balance ₹10,000; menu 1 Check Balance / 2 Deposit / 3 Withdraw / 4 Exit; functions `check_balance(balance)`, `deposit(balance, amount)`, `withdraw(balance, amount)`; refuse withdrawals larger than the balance (`Insufficient balance!`). Challenges: (1) reject 0/negative amounts with `Invalid amount!`; (2) PIN `1234` before the menu (`PIN verified!` / `Incorrect PIN!`); (3) daily withdrawal limit ₹20,000 (`Daily withdrawal limit exceeded!`).

**Algorithm (model):** Start → set balance = 10000 → input PIN; if wrong, show message and stop → repeat: show menu, input choice → 1: show balance; 2: input amount, call deposit; 3: input amount, call withdraw; 4: say thank you and stop; other: "Invalid choice!" → go back to menu → Stop.

**Model solution (not from course)**, including all three challenges. It uses a `while True` loop (from [ude4070cm/week-03-loops-and-algorithms](week-03-loops-and-algorithms.md)) so it can return to the menu:
```python
def check_balance(balance):
    print(f"Current Balance: ₹{balance}")


def deposit(balance, amount):
    if amount <= 0:                      # challenge 1
        print("Invalid amount!")
        return balance
    balance = balance + amount
    print("Amount deposited successfully.")
    return balance


def withdraw(balance, amount):
    if amount <= 0:                      # challenge 1
        print("Invalid amount!")
    elif amount > 20000:                 # challenge 3
        print("Daily withdrawal limit exceeded!")
    elif amount > balance:
        print("Insufficient balance!")
    else:
        balance = balance - amount
        print("Please collect your cash.")
    return balance


balance = 10000
pin = input("Enter your PIN: ")          # challenge 2

if pin != "1234":
    print("Incorrect PIN!")
else:
    print("PIN verified!")
    while True:
        print("========== ATM ==========")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            check_balance(balance)
        elif choice == "2":
            amount = int(input("Enter deposit amount: "))
            balance = deposit(balance, amount)
            check_balance(balance)
        elif choice == "3":
            amount = int(input("Enter withdrawal amount: "))
            balance = withdraw(balance, amount)
            check_balance(balance)
        elif choice == "4":
            print("Thank you for using the ATM!")
            break
        else:
            print("Invalid choice!")
```
Tested with the brief's sequence (PIN 1234; 1; deposit 5000; withdraw 3000; withdraw 20000; exit): balances ₹10000 → ₹15000 → ₹12000 → "Insufficient balance!" ₹12000 → "Thank you for using the ATM!". Wrong PIN 5678 → `Incorrect PIN!`.
Key idea: the functions **return the new balance**, and the caller re-assigns `balance = deposit(balance, amount)`, because `balance` inside the function is local (Week 2 scope rules).

### In-lecture exercises (L2 slides 7, 13, 19, 23; L3 slides 10, 13, 19, 25). Model solutions (not from course), except where a slide shows the code
```python
def shout(word):
    print(word.upper() + "!!!")

shout("python")
shout("functions")


def rectangle_area(width, height):
    """Return the area of a rectangle given its width and height."""
    return width * height

print(rectangle_area(4, 5))


def total_with_tip(bill, tip_percent=10):
    return bill + bill * tip_percent / 100

print(total_with_tip(50))
print(total_with_tip(50, 20))


def is_even(n):
    """Return True if n is divisible by 2."""
    return n % 2 == 0

def count_evens(a, b, c):
    """Count how many of a, b, c are even."""
    return int(is_even(a)) + int(is_even(b)) + int(is_even(c))

print(count_evens(2, 3, 4))


def min_max(numbers):
    return min(numbers), max(numbers)

lowest, highest = min_max([4, 9, 1, 7])
print(lowest, highest)


def describe_number(n):
    if n % 2 == 0:
        return "even"
    else:
        return "odd"

print(describe_number(7))


def letter_grade(score):
    """Convert a numeric score to a letter grade."""
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"

for s in [95, 83, 61, 40]:
    print(s, letter_grade(s))


def can_watch(age, with_guardian):
    if age >= 13 or with_guardian:
        return True
    else:
        return False

print(can_watch(10, True))
print(can_watch(10, False))


def classify_triangle(a, b, c):
    """Classify a triangle by its three side lengths."""
    if a <= 0 or b <= 0 or c <= 0:
        return "invalid"
    if a == b == c:
        return "equilateral"
    elif a == b or b == c or a == c:
        return "isosceles"
    else:
        return "scalene"

print(classify_triangle(3, 3, 3), classify_triangle(3, 3, 5), classify_triangle(3, 4, 5))


def safe_divide(a, b):
    if b == 0:
        return None
    return a / b

print(safe_divide(10, 2), safe_divide(1, 0))
```
Output: `PYTHON!!!`, `FUNCTIONS!!!`, `20`, `55.0`, `60.0`, `2`, `1 9`, `odd`, `95 A / 83 B / 61 D / 40 F`, `True`, `False`, `equilateral isosceles scalene`, `5.0 None`.

## Likely test points
- Parameter vs argument; positional vs keyword; positional must come before keyword args.
- What a function returns without `return` (**None**); predict `x = add_print(2, 3); print(x)`.
- `NameError` from using a local variable outside its function.
- Default parameter values: `total_with_tip(50)` → 55.0.
- Returning several values gives a **tuple**; unpacking.
- Docstring placement (first statement, triple quotes) and `help()`.
- `=` vs `==`; comparison operators incl. `in`, `is`.
- elif: first True branch wins; why order of grade thresholds matters.
- Truth tables for `and`/`or`; short-circuit evaluation.
- Falsy values (`0, 0.0, "", [], None`).
- Ternary syntax: `"adult" if age >= 18 else "minor"`.
- Guard clauses; IndentationError.
- Algorithm steps and flowchart symbols (oval start/end, parallelogram I/O, rectangle process, diamond decision, arrows); see [ude4070cm/week-03-loops-and-algorithms-part-2](week-03-loops-and-algorithms-part-2.md).
