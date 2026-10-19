---
title: "Week 4: Algorithms in Practice (Pizza, ATM, Linear and Binary Search)"
module: ude4070cm
week: 4
type: week
sources:
  - raw/ude4070cm/04-error-handling-robust-programming/exercise-1.docx.md
  - raw/ude4070cm/04-error-handling-robust-programming/exercise-2.docx.md
  - raw/ude4070cm/04-error-handling-robust-programming/exercise-3.docx.md
  - raw/ude4070cm/04-error-handling-robust-programming/k-exercise-4.docx.md
  - raw/ude4070cm/03-recursion-algorithmic-problem-solving/algorithms-in-python.pptx.md
---

# Week 4: Algorithms in Practice: Search, Sort, Tkinter

Module: [ude4070cm/overview](overview.md) · Previous: [ude4070cm/week-03-loops-and-algorithms-part-3](week-03-loops-and-algorithms-part-3.md) · Continued: [ude4070cm/week-04-searching-sorting-tkinter-part-2](week-04-searching-sorting-tkinter-part-2.md) (bubble sort, Tkinter app, test points)

LMS folder: "04 Error Handling & Robust Programming". **There are no lecture slides in this folder, only exercise sheets**, and none of them use `try/except`. In practice the week applies Weeks 2–3 (conditionals, loops, linear/binary search, bubble sort) and adds a **Tkinter GUI**. "Robustness" appears as input validation (invalid menu choice, insufficient balance, not found).
*Paths: `raw/.../` = `raw/ude4070cm/04-error-handling-robust-programming/`. No answer files exist except a partial one for exercise 9, so solutions are model solutions. Each was run with `uv run python` and piped sample input.*

## Method used in every exercise
Each sheet asks for **Task 1 plain-English algorithm → Task 2 pseudocode → Task 3 Python** (raw/.../exercise-1.docx.md). Pseudocode keywords listed by the sheets: `START, SET, DISPLAY, INPUT, IF, ELSE IF, ELSE, FOR, WHILE, OUTPUT, STOP`.

Theory refresher (from [ude4070cm/week-03-loops-and-algorithms-part-2](week-03-loops-and-algorithms-part-2.md)):
- **Linear search**: check items one by one from the start; works on any order; O(n).
- **Binary search**: list must be **sorted**; compare with the middle, discard half; O(log n).
- **Position vs index**: Python indexes from 0, but the sheets show "Position" counting from 1, so print `index + 1`.

## Exercises in this week (part 1)

### Exercise 1: Pizza order calculator (raw/.../exercise-1.docx.md)
**Task:** size Small $8 / Medium $10 / Large $12; extra cheese $2 (yes) or $0; show pizza price, cheese, total. **Challenge:** extra topping $3 (yes/no).

Algorithm (model): 1 Start. 2 Display welcome. 3 Input size. 4 Input cheese choice (and topping choice). 5 Set pizza price from size using IF / ELSE IF. 6 Add $2 if cheese = yes, $3 if topping = yes. 7 Display the total price. 8 Stop.

Pseudocode (model):
```
START
INPUT size, cheese, topping
IF size = "small" THEN price = 8
ELSE IF size = "medium" THEN price = 10
ELSE IF size = "large" THEN price = 12
ELSE OUTPUT "Invalid size!"
IF cheese = "yes" THEN cheese_price = 2 ELSE cheese_price = 0
IF topping = "yes" THEN topping_price = 3 ELSE topping_price = 0
OUTPUT price, cheese_price, topping_price, price + cheese_price + topping_price
STOP
```
**Model solution (not from course)**, including the challenge:
```python
print("Welcome to Python Pizza!")
size = input("Enter pizza size: ").strip().lower()
cheese = input("Do you want extra cheese? ").strip().lower()
topping = input("Do you want an extra topping? ").strip().lower()   # challenge

if size == "small":
    pizza_price = 8
elif size == "medium":
    pizza_price = 10
elif size == "large":
    pizza_price = 12
else:
    pizza_price = 0
    print("Invalid size!")

if cheese == "yes":
    cheese_price = 2
else:
    cheese_price = 0

if topping == "yes":
    topping_price = 3
else:
    topping_price = 0

if pizza_price > 0:
    total = pizza_price + cheese_price + topping_price
    print(f"Pizza Price: ${pizza_price}")
    print(f"Extra Cheese: ${cheese_price}")
    print(f"Extra Topping: ${topping_price}")
    print(f"Total Price: ${total}")
    print("Thank you for your order!")
```
Tests: Medium/yes/no → Total $12; Large/yes/yes → $17; "huge" → `Invalid size!`. `.strip().lower()` makes "Medium", "medium " and "MEDIUM" all match.

### Exercise 2: Mini ATM (raw/.../exercise-2.docx.md)
**Task:** start balance $1000; menu 1 Check Balance, 2 Deposit, 3 Withdraw, 4 Exit; refuse withdrawals above the balance ("Insufficient balance!"); message for invalid choice; exit message "Thank you for using the ATM! / Goodbye!". (Same idea as Week 2's ATM, but without separate functions.)

Algorithm (model): 1 Start. 2 Set balance = 1000. 3 Display menu. 4 Input choice. 5 If 1, display balance. 6 If 2, input amount, add, display new balance. 7 If 3, input amount; if amount ≤ balance subtract and display, else "Insufficient balance!". 8 If 4, display goodbye and stop; any other choice gives "Invalid choice"; go back to 3. 9 Stop.

**Model solution (not from course):**
```python
balance = 1000
print("Welcome to Mini ATM")

while True:
    print("===== MINI ATM =====")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")
    choice = input("Enter your choice: ")

    if choice == "1":
        print(f"Your current balance is: ${balance}")
    elif choice == "2":
        amount = int(input("Enter deposit amount: "))
        balance = balance + amount
        print("Deposit successful!")
        print(f"Your new balance is: ${balance}")
    elif choice == "3":
        amount = int(input("Enter withdrawal amount: "))
        if amount <= balance:
            balance = balance - amount
            print("Withdrawal successful!")
            print(f"Your remaining balance is: ${balance}")
        else:
            print("Insufficient balance!")
    elif choice == "4":
        print("Thank you for using the ATM!")
        print("Goodbye!")
        break
    else:
        print("Invalid choice! Please enter 1-4.")
```
Test (1; deposit 500; withdraw 200; withdraw 9999; 7; 4) → $1000, $1500, $1300, Insufficient balance!, Invalid choice, Goodbye!

### Exercise 3: Parcel tracking with linear search (raw/.../exercise-3.docx.md)
**Task:** tracking numbers PK101, PK205, PK310, PK415, PK520, PK625, PK730 in a list; user enters one; search **one by one from the beginning**; print "Parcel found! / Position: 4" or "Parcel not found!". **Challenge:** also show a delivery status (PK101 Order Received, PK205 In Transit, PK310 Out for Delivery, PK415 Delivered, PK520 In Transit, PK625 Order Received, PK730 Delivered).

Pseudocode (model): `START / SET tracking list / INPUT target / SET found = -1 / FOR i = 0 TO length−1: IF list[i] = target THEN found = i; STOP LOOP / IF found ≠ -1 OUTPUT "Parcel found!", found+1 ELSE OUTPUT "Parcel not found!" / STOP`.

**Model solution (not from course)**, with challenge (status stored in a parallel list at the same index):
```python
tracking_numbers = ["PK101", "PK205", "PK310", "PK415", "PK520", "PK625", "PK730"]
statuses = ["Order Received", "In Transit", "Out for Delivery", "Delivered",
            "In Transit", "Order Received", "Delivered"]          # challenge

print("===== PARCEL TRACKING SYSTEM =====")
target = input("Enter tracking number: ").strip().upper()

found_index = -1
for i in range(len(tracking_numbers)):        # linear search: check one by one
    if tracking_numbers[i] == target:
        found_index = i
        break

if found_index != -1:
    print("Parcel found!")
    print("Position:", found_index + 1)        # position counts from 1
    print("Status:", statuses[found_index])
else:
    print("Parcel not found!")
```
Tests: PK415 → found, Position 4, Delivered; pk999 → Parcel not found!

### Exercise 4: Student ID search with binary search (raw/.../k-exercise-4.docx.md)
**Task:** sorted IDs 1021, 1045, 1078, 1102, 1135, 1170, 1204, 1248, 1280, 1325; binary search for the entered ID; "Student ID found! / Position: 6" or "Student ID not found!". **Challenge:** count comparisons (1170 → 3).

Pseudocode (model): `START / SET ids, low = 0, high = length−1, comparisons = 0 / INPUT target / WHILE low ≤ high: mid = (low+high) DIV 2; comparisons += 1; IF ids[mid] = target THEN found; STOP LOOP ELSE IF target < ids[mid] THEN high = mid−1 ELSE low = mid+1 / END WHILE / OUTPUT result / STOP`.

**Model solution (not from course):**
```python
student_ids = [1021, 1045, 1078, 1102, 1135, 1170, 1204, 1248, 1280, 1325]

print("===== STUDENT ID SEARCH =====")
target = int(input("Enter Student ID: "))

low = 0
high = len(student_ids) - 1
position = -1
comparisons = 0                                # challenge

while low <= high:
    mid = (low + high) // 2
    comparisons = comparisons + 1
    if student_ids[mid] == target:
        position = mid
        break
    elif target < student_ids[mid]:
        high = mid - 1                         # search left half
    else:
        low = mid + 1                          # search right half

if position != -1:
    print("Student ID found!")
    print("Position:", position + 1)
    print("Comparisons:", comparisons)
else:
    print("Student ID not found!")
```
Tests: 1170 → Position 6, Comparisons 3 (mid values 1135 → 1248 → 1170, matching the sheet); 1150 → not found.
