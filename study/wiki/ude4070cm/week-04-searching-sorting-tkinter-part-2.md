---
title: "Week 4 (part 2): Bubble Sort, Tkinter Order Finder, Likely Test Points"
module: ude4070cm
week: 4
type: week
sources:
  - raw/ude4070cm/04-error-handling-robust-programming/exercise-5.docx.md
  - raw/ude4070cm/04-error-handling-robust-programming/exercise8.docx.md
  - raw/ude4070cm/04-error-handling-robust-programming/exercise9.docx.md
  - raw/ude4070cm/01-consolidating-python-advanced-syntax/excercise-6.docx.md
---

# Week 4 (part 2): Bubble Sort, Tkinter Order Finder

Back to [ude4070cm/week-04-searching-sorting-tkinter](week-04-searching-sorting-tkinter.md) · Module: [ude4070cm/overview](overview.md) · Next: [ude4070cm/week-05-sorting-exercises](week-05-sorting-exercises.md)
*Paths: `raw/.../` = `raw/ude4070cm/04-error-handling-robust-programming/`. Each solution was run with `uv run python`.*

## Exercises in this week (part 2)

### Exercise 5: Bubble sort of marks, no sort() allowed (raw/.../exercise-5.docx.md)
**Task:** sort 75, 45, 90, 32, 68, 55 ascending with bubble sort. Part 1 algorithm in your own words; Part 2 pseudocode with **outer loop, inner loop, comparison, swap**; Part 3 Python. **Do not use `sort()` or `sorted()`.**

Algorithm (model): Go through the list comparing each pair of neighbours; swap them if the left is bigger. After one full pass the biggest value is at the end. Repeat for the remaining unsorted part (n−1 passes in total).

Pseudocode (model):
```
SET marks = [75, 45, 90, 32, 68, 55]
SET n = LENGTH(marks)
FOR i FROM 0 TO n-2                 // outer loop: passes
    FOR j FROM 0 TO n-2-i           // inner loop: neighbours
        IF marks[j] > marks[j+1]    // compare
            SET temp = marks[j]     // swap
            SET marks[j] = marks[j+1]
            SET marks[j+1] = temp
        END IF
    END FOR
END FOR
OUTPUT marks
```
**Model solution (not from course)**, showing the swap with a `temp` variable (the Week 1 "old way"); `a, b = b, a` also works:
```python
marks = [75, 45, 90, 32, 68, 55]
print("Original marks:", marks)

n = len(marks)
for i in range(n - 1):
    for j in range(n - 1 - i):
        if marks[j] > marks[j + 1]:
            temp = marks[j]
            marks[j] = marks[j + 1]
            marks[j + 1] = temp

print("Sorted marks:", marks)
```
Output: `Sorted marks: [32, 45, 55, 68, 75, 90]`.

### Exercises 8 and 9: Food delivery order finder, Tkinter + linear search (raw/.../exercise8.docx.md, raw/.../exercise9.docx.md)
**Task (both sheets identical):** a Tkinter window "🍕 FOOD DELIVERY SYSTEM" with an "Enter Order ID" entry box and a **Search Order** button. Using **linear search** over the orders:

| Order ID | Customer | Food |
|---|---|---|
| 1001 | Ali | Pizza |
| 1002 | Sara | Burger |
| 1003 | John | Fried Chicken |
| 1004 | Aisha | Pasta |
| 1005 | David | Biryani |
| 1006 | Maria | Sandwich |
| 1007 | Ahmed | Shawarma |

Show "✓ Order Found! / Customer / Food / Position" (1004 → Aisha, Pasta, Position 4; 1007 → Ahmed, Shawarma, 7) or "✗ Order Not Found!" (1010).

**What the course answer gives:** exercise9 includes **only the GUI layout** (window 400x350, title label Arial 18 bold, entry Arial 14 width 20, "Search Order" and "Clear" buttons, result label). It **omits** `import tkinter as tk`, the data, and the `search_order` and `clear` functions the buttons call, so it does not run as given. The complete version below keeps the course's layout and fills in the missing parts.

**Solution (layout from exercise9 answer; data, search and clear functions are a model solution, not from course):**
```python
import tkinter as tk

order_ids = [1001, 1002, 1003, 1004, 1005, 1006, 1007]
customers = ["Ali", "Sara", "John", "Aisha", "David", "Maria", "Ahmed"]
foods = ["Pizza", "Burger", "Fried Chicken", "Pasta", "Biryani", "Sandwich", "Shawarma"]


def linear_search(items, target):
    """Return the index of target in items, or -1 if it is not there."""
    for i in range(len(items)):
        if items[i] == target:
            return i
    return -1


def search_order():
    text = order_entry.get().strip()
    if not text.isdigit():
        result_label.config(text="Please enter a numeric Order ID.", fg="red")
        return
    index = linear_search(order_ids, int(text))
    if index != -1:
        result_label.config(
            text=f"✓ Order Found!\nCustomer: {customers[index]}\n"
                 f"Food: {foods[index]}\nPosition: {index + 1}",
            fg="green",
        )
    else:
        result_label.config(text="✗ Order Not Found!", fg="red")


def clear():
    order_entry.delete(0, tk.END)
    result_label.config(text="")


# Create window
window = tk.Tk()
window.title("Food Delivery System")
window.geometry("400x350")

title_label = tk.Label(window, text="🍕 FOOD DELIVERY SYSTEM", font=("Arial", 18, "bold"))
title_label.pack(pady=20)

order_label = tk.Label(window, text="Enter Order ID:", font=("Arial", 12))
order_label.pack()

order_entry = tk.Entry(window, font=("Arial", 14), width=20)
order_entry.pack(pady=10)

search_button = tk.Button(window, text="Search Order", font=("Arial", 12, "bold"),
                          command=search_order)
search_button.pack(pady=10)

clear_button = tk.Button(window, text="Clear", font=("Arial", 11), command=clear)
clear_button.pack()

result_label = tk.Label(window, text="", font=("Arial", 12), justify="left")
result_label.pack(pady=20)

window.mainloop()
```
Verified by driving the GUI in a script: 1004 → `✓ Order Found! Customer: Aisha Food: Pasta Position: 4`; 1007 → Ahmed/Shawarma/7; 1010 → `✗ Order Not Found!`; "abc" → validation message; Clear empties the result.

New Tkinter pieces (vs the Week 1 welcome window, raw/ude4070cm/01-consolidating-python-advanced-syntax/excercise-6.docx.md):
| Widget / method | What it does |
|---|---|
| `tk.Entry(window, font=..., width=...)` | single-line text box |
| `entry.get()` | read the typed text (**always a string** → convert with `int()`) |
| `entry.delete(0, tk.END)` | clear the box |
| `tk.Button(window, text=..., command=func)` | runs `func` when clicked. Pass the function **name without ()** |
| `label.config(text=..., fg=...)` | change a label after it was created |
| `font=("Arial", 18, "bold")` | family, size, style |
| `justify="left"` | align multi-line label text |

**Robustness:** `.isdigit()` checks the input before `int()`, so typing letters shows a message instead of crashing with ValueError. This is the "robust programming" idea of this week's folder title.

## Common mistakes this week
- Printing the **index** (0-based) when the sheet wants the **position** (1-based).
- Binary search on an **unsorted** list; forgetting `low <= high`, or writing `mid = (low + high) / 2` (float, can't index).
- Bubble sort inner range `range(n)` instead of `range(n - 1 - i)` → `IndexError` on `marks[j + 1]`.
- Tkinter: `command=search_order()` (calls it once at start-up) instead of `command=search_order`; defining the button before the function exists; forgetting `mainloop()`.
- Comparing `entry.get()` (a str) with ints in the list without converting.
- Case-sensitive text comparison ("Medium" ≠ "medium"); fix with `.lower()`.

## Likely test points
- Write pseudocode for linear and binary search; trace binary search (low/high/mid) on a sorted list and count comparisons.
- State the precondition for binary search (sorted) and the Big O of each search.
- Trace one pass of bubble sort; how many passes for n items (n−1); swap with a temp variable.
- if / elif / else menu logic; validating input (amount ≤ balance, invalid choice).
- Tkinter basics: `Tk()`, `title`, `geometry`, `Label`, `Entry`, `Button(command=)`, `pack(pady=)`, `get()`, `config()`, `mainloop()`.
