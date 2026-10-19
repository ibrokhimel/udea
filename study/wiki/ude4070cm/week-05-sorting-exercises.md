---
title: "Week 5: Search and Sort Exercises (Binary Search, Descending Bubble Sort, Selection Sort)"
module: ude4070cm
week: 5
type: week
sources:
  - raw/ude4070cm/05-boolean-logic-programming-paradigms/programming-exercise-1.docx.md
  - raw/ude4070cm/05-boolean-logic-programming-paradigms/programming-exercise-2.docx.md
  - raw/ude4070cm/05-boolean-logic-programming-paradigms/programming-exercise-3.docx.md
  - raw/ude4070cm/05-boolean-logic-programming-paradigms/5-sorting-algorithms-every-programmer-should-know.mp4.md
  - raw/ude4070cm/03-recursion-algorithmic-problem-solving/algorithms-in-python.pptx.md
---

# Week 5: Search and Sort as Functions

Module: [ude4070cm/overview](overview.md) · Previous: [ude4070cm/week-04-searching-sorting-tkinter-part-2](week-04-searching-sorting-tkinter-part-2.md)

LMS folder: "05 Boolean Logic & Programming Paradigms". **There are no slides on Boolean logic or paradigms in this folder**: it holds three programming exercises plus the video "5 sorting algorithms every programmer should know" (not transcribed). (For Boolean logic see [ude4070cm/week-02-functions-and-conditionals](week-02-functions-and-conditionals.md) §10; for language paradigms see [ude4070cm/week-01-python-basics](week-01-python-basics.md) §1.)
*Paths: `raw/.../` = `raw/ude4070cm/05-boolean-logic-programming-paradigms/`. No answer files were provided; all solutions are model solutions, run with `uv run python`.*

## What's new this week
The algorithms from Weeks 3–4 are now **wrapped in functions** that take a list and **return** a result, which brings together Week 2 (functions, `return`) and Week 3 (loops, algorithms).

| Algorithm | Key steps (as the sheets phrase them) | Big O |
|---|---|---|
| Binary search | `low`, `high` boundaries → `while` → middle index → compare → go right if target bigger, left if smaller → return index or -1 | O(log n) |
| Bubble sort (descending) | `len()` → outer `for` = passes → inner `for` = neighbours → swap if current **smaller** than next | O(n²) |
| Selection sort | outer `for` = current position → `min_index = i` → inner `for` finds smaller → swap after inner loop | O(n²) |

(raw/.../programming-exercise-1.docx.md, -2, -3; complexities from raw/ude4070cm/03-recursion-algorithmic-problem-solving/algorithms-in-python.pptx.md)

**Ascending ↔ descending** in bubble sort is just the comparison: `>` gives ascending, `<` gives descending.

## Exercises in this week

### Exercise 1: Gaming tournament leaderboard, binary search (raw/.../programming-exercise-1.docx.md)
**Task:** sorted `scores = [120, 250, 380, 450, 520, 610, 750, 880, 950, 1200]`. Write `binary_search(scores, target)` with `low`/`high`, a `while` loop and middle index; return index or -1. Ask the user for a score: 750 → "Congratulations! Score found. / Score: 750 / Index: 6"; 700 → "Score not found on the leaderboard!". **Challenge:** count iterations.

**Model solution (not from course):** returns a tuple `(index, iterations)` for the challenge:
```python
def binary_search(scores, target):
    """Return (index, iterations); index is -1 if target is not found."""
    low = 0
    high = len(scores) - 1
    iterations = 0
    while low <= high:
        iterations = iterations + 1
        mid = (low + high) // 2
        if scores[mid] == target:
            return mid, iterations
        elif target > scores[mid]:
            low = mid + 1          # right half
        else:
            high = mid - 1         # left half
    return -1, iterations


scores = [120, 250, 380, 450, 520, 610, 750, 880, 950, 1200]
target = int(input("Enter the score to search: "))
index, iterations = binary_search(scores, target)

if index != -1:
    print("Congratulations! Score found.")
    print(f"Score: {target}")
    print(f"Index: {index}")
else:
    print("Score not found on the leaderboard!")
print(f"Iterations: {iterations}")      # challenge
```
Tests: 750 → Index 6, 4 iterations (mids 520 → 880 → 610 → 750); 700 → not found after 4 iterations.
Note the sheet asks for **Index** (0-based) here, not Position.

### Exercise 2: Product price sorter, bubble sort descending (raw/.../programming-exercise-2.docx.md)
**Task:** `prices = [2499, 799, 3499, 1299, 599, 1999]`; `bubble_sort(prices)` using `len()`, outer and inner `for` loops, swap if the current price is **smaller** than the next; return and display highest → lowest. **Challenge:** show most expensive and cheapest price.

**Model solution (not from course):**
```python
def bubble_sort(prices):
    """Sort prices from highest to lowest using bubble sort."""
    n = len(prices)
    for i in range(n - 1):                     # passes
        for j in range(n - 1 - i):             # neighbours
            if prices[j] < prices[j + 1]:      # smaller first -> swap
                prices[j], prices[j + 1] = prices[j + 1], prices[j]
    return prices


prices = [2499, 799, 3499, 1299, 599, 1999]
print("Original prices:", prices)
sorted_prices = bubble_sort(prices.copy())
print("Prices from highest to lowest:")
print(sorted_prices)

# Challenge
print("Most expensive product price:", sorted_prices[0])
print("Cheapest product price:", sorted_prices[-1])
```
Output: `[3499, 2499, 1999, 1299, 799, 599]`, most expensive 3499, cheapest 599.
`prices.copy()` keeps the original list unchanged: the function sorts **in place**, so without a copy "Original prices" would also be sorted if printed afterwards.

### Exercise 3: Delivery time organizer, selection sort (raw/.../programming-exercise-3.docx.md)
**Task:** `delivery_times = [35, 12, 28, 8, 45, 18, 15]` (minutes); `selection_sort(items)` ascending using `min_index = i`, inner loop, swap after the inner loop. **Bonus:** shortest, longest, average.

**Model solution (not from course):**
```python
def selection_sort(items):
    """Sort items from smallest to largest using selection sort."""
    n = len(items)
    for i in range(n):
        min_index = i                          # assume current is smallest
        for j in range(i + 1, n):
            if items[j] < items[min_index]:
                min_index = j
        items[i], items[min_index] = items[min_index], items[i]
    return items


delivery_times = [35, 12, 28, 8, 45, 18, 15]
print("Original delivery times:", delivery_times)
sorted_times = selection_sort(delivery_times.copy())
print("Delivery times from shortest to longest:")
print(sorted_times)

# Bonus challenge
print("Shortest delivery time:", sorted_times[0], "minutes")
print("Longest delivery time:", sorted_times[-1], "minutes")
average = sum(sorted_times) / len(sorted_times)
print(f"Average delivery time: {average:.2f} minutes")
```
Output: `[8, 12, 15, 18, 28, 35, 45]`; shortest 8, longest 45, average 23.00 minutes.

Trace of the first two passes: i=0 → smallest is 8 (index 3) → swap with 35 → `[8, 12, 28, 35, 45, 18, 15]`; i=1 → 12 already smallest → no change.

## Common mistakes
- Binary search on an unsorted list; `while low < high` (misses the last item); not moving `low`/`high` past `mid` (infinite loop).
- Swapping **inside** the inner loop in selection sort (that's closer to bubble sort); the swap belongs **after** the inner loop.
- Forgetting `return` in the sort function → the caller gets `None`.
- Mixing up "Index" (0-based) and "Position" (1-based) in output.

## Likely test points
- Write or complete `binary_search(list, target)`; count iterations for a given target.
- Change bubble sort from ascending to descending (flip `>` to `<`).
- Trace selection sort pass by pass; what `min_index` holds after the inner loop.
- Why functions should `return` the sorted list; in-place sorting vs a copy.
- Min / max / average of a sorted list: `lst[0]`, `lst[-1]`, `sum(lst) / len(lst)`.
