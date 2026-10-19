---
title: "Week 3 (part 3): Exercises and Likely Test Points"
module: ude4070cm
week: 3
type: week
sources:
  - raw/ude4070cm/03-recursion-algorithmic-problem-solving/exercise-1.docx.md
  - raw/ude4070cm/03-recursion-algorithmic-problem-solving/exercise-1-ans.docx.md
  - raw/ude4070cm/03-recursion-algorithmic-problem-solving/exercise-2.docx.md
  - raw/ude4070cm/03-recursion-algorithmic-problem-solving/--8byg-exercise-2-ans.docx.md
  - raw/ude4070cm/03-recursion-algorithmic-problem-solving/exercise-3.docx.md
  - raw/ude4070cm/03-recursion-algorithmic-problem-solving/lecture-4-loops.pptx.md
---

# Week 3 (part 3): Exercises and Likely Test Points

Back to [ude4070cm/week-03-loops-and-algorithms](week-03-loops-and-algorithms.md) · [ude4070cm/week-03-loops-and-algorithms-part-2](week-03-loops-and-algorithms-part-2.md) · Next: [ude4070cm/week-04-searching-sorting-tkinter](week-04-searching-sorting-tkinter.md)
*Paths: `raw/.../` = `raw/ude4070cm/03-recursion-algorithmic-problem-solving/`. Every solution was run with `uv run python` and piped sample input.*

Each exercise asks you to go **Inputs → Outputs → Algorithm → Pseudocode → Python**, which is the 5-step approach from the algorithms deck.

## Exercises in this week

### Exercise 1: Mobile data usage tracker (raw/.../exercise-1.docx.md; answer: exercise-1-ans.docx.md)
**Task:** monthly limit 20 GB. Read data used for each of **7 days**; compute total, average, highest day and amount, remaining data; print "Monthly data limit exceeded!" or "…not exceeded." **Challenge:** predicted monthly usage = average × 30; warn if > 20 GB.
- Inputs: daily usage × 7 (and the 20 GB limit).
- Outputs: total, average, highest usage + day, remaining data, limit status, prediction.
- Pseudocode (model): `START / SET total=0, highest=0, highest_day=0 / FOR day = 1 TO 7: INPUT usage; total = total + usage; IF usage > highest THEN highest = usage; highest_day = day END IF / END FOR / average = total / 7; remaining = 20 − total / IF total > 20 DISPLAY "exceeded" ELSE "not exceeded" / predicted = average × 30 / IF predicted > 20 DISPLAY warning / STOP`.

**Solution (from the answer file; indentation restored):**
```python
monthly_limit = 20
total_usage = 0
highest_usage = 0
highest_day = 0

for day in range(1, 8):
    usage = float(input("Enter data used on Day " + str(day) + " (GB): "))
    total_usage = total_usage + usage
    if usage > highest_usage:
        highest_usage = usage
        highest_day = day

# Calculate average
average_usage = total_usage / 7

# Calculate remaining data
remaining_data = monthly_limit - total_usage

# Display report
print("\n========== DATA USAGE REPORT ==========")
print("Total Usage:", round(total_usage, 2), "GB")
print("Average Daily Usage:", round(average_usage, 2), "GB")
print("Highest Usage:", round(highest_usage, 2), "GB")
print("Highest Usage Day: Day", highest_day)
print("Remaining Data:", round(remaining_data, 2), "GB")

# Check monthly limit
if total_usage > monthly_limit:
    print("WARNING: Monthly data limit exceeded!")
else:
    print("Monthly data limit not exceeded.")

# Predict monthly usage
predicted_monthly_usage = average_usage * 30
print("\n========== PREDICTION ==========")
print("Predicted Monthly Usage:", round(predicted_monthly_usage, 2), "GB")

# Prediction warning
if predicted_monthly_usage > monthly_limit:
    print("Warning: You may exceed your monthly data limit!")
else:
    print("You are unlikely to exceed your monthly data limit.")
```
Sample (2, 3.5, 1, 4, 2.5, 3, 1): total 17.0 GB, average 2.43, highest 4.0 on Day 4, remaining 3.0, "not exceeded", predicted 72.86 GB → warning. Patterns used: **accumulator** (total) and **running maximum** (highest).

### Exercise 2: Smart cinema seat analyzer (raw/.../exercise-2.docx.md; answer: --8byg-exercise-2-ans.docx.md)
**Task:** 20 seats; for each seat enter 1 = Available, 2 = Booked. Count booked and available, booking percentage, first and last available seat; status **Full** (all booked), **Almost Full** (≥ 80% booked), else **Available**.

**Solution (from the answer file; indentation restored):**
```python
booked_seats = 0
available_seats = 0
first_available = 0
last_available = 0

for seat in range(1, 21):
    status = int(input("Enter status for Seat " + str(seat) +
                       " (1 = Available, 2 = Booked): "))
    if status == 1:
        available_seats = available_seats + 1
        if first_available == 0:
            first_available = seat
        last_available = seat
    elif status == 2:
        booked_seats = booked_seats + 1
    else:
        print("Invalid choice")

# Calculate booking percentage
booking_percentage = (booked_seats / 20) * 100

# Display report
print("\n========== CINEMA REPORT ==========")
print("Booked Seats:", booked_seats)
print("Available Seats:", available_seats)
print("Booking Percentage:", booking_percentage, "%")

if first_available != 0:
    print("First Available Seat:", first_available)
    print("Last Available Seat:", last_available)
else:
    print("No seats available")

# Cinema status
if booked_seats == 20:
    print("Status: Cinema Full")
elif booking_percentage >= 80:
    print("Status: Cinema Almost Full")
else:
    print("Status: Seats Available")
```
Sample (seats 1, 4, 20 available, others booked): Booked 17, Available 3, 85.0 %, first 1, last 20, "Cinema Almost Full".
Tricks: `first_available` is set only while it is still 0 (first time); `last_available` is overwritten every time, so it ends as the last one. Note: an invalid entry (e.g. 3) is counted as neither booked nor available.

### Exercise 3: Bubble sort of student marks (raw/.../exercise-3.docx.md)
**Task:** sort [75, 42, 89, 56, 64] ascending with bubble sort; show original and sorted. **Challenge:** descending.
- Algorithm (model): 1 Store marks. 2 Repeat n−1 passes. 3 In each pass compare each pair of neighbours. 4 If the left is greater than the right, swap. 5 After each pass the largest unsorted value is at the end. 6 Display the list.
- Pseudocode (model): `FOR i = 0 TO n−2: FOR j = 0 TO n−2−i: IF marks[j] > marks[j+1] THEN SWAP marks[j], marks[j+1]`.

**Model solution (not from course):**
```python
marks = [75, 42, 89, 56, 64]
print("Original Marks:", marks)

n = len(marks)
for i in range(n - 1):                 # passes
    for j in range(n - 1 - i):         # compare neighbours
        if marks[j] > marks[j + 1]:
            marks[j], marks[j + 1] = marks[j + 1], marks[j]

print("Sorted Marks:", marks)

# Challenge: descending order - just flip the comparison
for i in range(n - 1):
    for j in range(n - 1 - i):
        if marks[j] < marks[j + 1]:
            marks[j], marks[j + 1] = marks[j + 1], marks[j]

print("Descending Marks:", marks)
```
Output: `Sorted Marks: [42, 56, 64, 75, 89]`, `Descending Marks: [89, 75, 64, 56, 42]`.

### In-lecture loop exercises (raw/.../lecture-4-loops.pptx.md slides 7, 12, 17, 19, 25). Model solutions (not from course); FizzBuzz is on the slide
```python
count = 5
while count > 0:
    print(count)
    count = count - 1
print("Liftoff!")

for i in range(1, 11):
    print(f"7 x {i} = {7 * i}")

scores = [88, 92, 79, 95, 84]
total = 0
for s in scores:
    total += s
average = total / len(scores)
print(round(average, 1))

numbers = [3, 7, 12, 9, 21, 4]
for n in numbers:
    if n > 10:
        print(n)
        break

for i, color in enumerate(["red", "blue"]):
    print(i, color)

numbers = [4, 15, 8, 23, 42, 7]
evens = [n for n in numbers if n % 2 == 0]
print(evens)

for i in range(1, 16):
    if i % 15 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)
```
Output: `5 4 3 2 1 Liftoff!`; 7-times table `7 x 1 = 7` … `7 x 10 = 70`; average `87.6`; first match `12`; `0 red / 1 blue`; `[4, 8, 42]`; FizzBuzz (shown to 15 here; the slide goes to 30).

## Likely test points
- Predict while-loop output (`n = 5; while n > 0: print(n); n -= 2` → 5 3 1).
- What `range(a, b, step)` produces; stop is **excluded**; `range(5, 0, -1)`.
- `for` vs `while`: when to use each; infinite loops and their cause.
- `break` vs `continue` output.
- Nested loop count (4 × 3 = 12).
- Accumulator pattern; `+=`.
- `enumerate()`; list comprehension shape.
- Definition and **5 properties** of an algorithm; which property a bad example breaks.
- Decomposition, pattern recognition, abstraction, algorithm design.
- **Flowchart symbols**; pseudocode keywords (INPUT, SET, IF/ELSE, FOR, WHILE, OUTPUT).
- Linear vs binary search: requirement (sorted), Big O (O(n) vs O(log n)), `mid = (low + high) // 2`.
- Bubble / selection / insertion: idea, O(n²); merge sort O(n log n).
- Recursion: base case vs recursive case; `factorial(4)` = 24.
- Greedy isn't always optimal (coins 4, 3, 1 → 6). Memoization = DP.
