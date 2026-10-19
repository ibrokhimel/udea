---
title: "Week 3 (part 2): Algorithm Families (Search, Sort, Recursion, Greedy, DP, Backtracking)"
module: ude4070cm
week: 3
type: week
sources:
  - raw/ude4070cm/03-recursion-algorithmic-problem-solving/algorithms-in-python.pptx.md
---

# Week 3 (part 2): Algorithm Families

Back to [ude4070cm/week-03-loops-and-algorithms](week-03-loops-and-algorithms.md) · Next: [ude4070cm/week-03-loops-and-algorithms-part-3](week-03-loops-and-algorithms-part-3.md) (exercises) · Module: [ude4070cm/overview](overview.md)
*All facts on this page come from `raw/ude4070cm/03-recursion-algorithmic-problem-solving/algorithms-in-python.pptx.md` (deck slide numbers in brackets). All code was run with `uv run python`.*

## The 8 families (slide "15")
| Family | Idea |
|---|---|
| Searching | find an item in a collection |
| Sorting | arrange items in order |
| Recursion | a function calls itself on a smaller problem |
| Divide & conquer | split, solve the pieces, combine |
| Greedy | take the best choice available right now |
| Dynamic programming | remember sub-answers so work is never repeated |
| Backtracking | try a path, undo if it fails |
| Brute force | try every possibility until one works |

## 1. Linear search (slide 16)
Check every item **one by one from the start** until you find the target. List can be in **any order**. Best case **O(1)**, worst case **O(n)**. Use when the list is small/unsorted, you search once, or simplicity matters.
```python
def linear_search(items, target):
    for i in range(len(items)):
        if items[i] == target:
            return i      # found
    return -1             # not found

print(linear_search([7, 3, 9, 5, 1], 5))  # 3
```

## 2. Binary search (slides 17–18)
**Requirement: the list must be sorted.** Look at the middle; throw away the half that can't contain the target. Like a number-guessing game ("higher or lower?"). 10 items → 3 steps; 1,000,000 items → about 20 steps. Time **O(log n)**, space **O(1)**. `mid = (low + high) // 2`; `//` makes it a whole index. Python's `bisect` module does this for you.
```python
def binary_search(items, target):
    low, high = 0, len(items) - 1
    while low <= high:
        mid = (low + high) // 2
        if items[mid] == target:
            return mid            # found
        elif items[mid] < target:
            low = mid + 1         # go right
        else:
            high = mid - 1        # go left
    return -1                     # not found

print(binary_search([2, 5, 8, 12, 16, 23, 38, 56, 72, 91], 23))  # 5
```
Trace for 23: middle 16 → go right; middle 56 → go left; middle 23 → found.

## 3. Sorting overview (slide 19)
Why sort: binary search needs sorted data; easier for people to read; a building block for other algorithms.

| Algorithm | Worst time | Idea |
|---|---|---|
| Bubble | O(n²) | swap neighbours |
| Selection | O(n²) | pick the smallest |
| Insertion | O(n²) (best O(n)) | insert into place |
| Merge | O(n log n) | divide and merge |
| `sorted()` | O(n log n) | Python built-in |

### Bubble sort (slide 20)
Compare **neighbours** and swap if in the wrong order; after each pass the **largest value "bubbles" to the end**. O(n²) time, O(1) space; best for learning.
```python
def bubble_sort(arr):
    n = len(arr)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

print(bubble_sort([5, 3, 8, 1]))   # [1, 3, 5, 8]
```
Pass 1 on [5, 3, 8, 1]: 5>3 swap → [3,5,8,1]; 5<8 keep; 8>1 swap → [3,5,1,8]: 8 is in place.

### Selection sort (slide 21)
Find the **smallest item in the unsorted part** and swap it to the front. O(n²) time, O(1) space, **at most n swaps**.
```python
def selection_sort(arr):
    for i in range(len(arr)):
        min_idx = i
        for j in range(i + 1, len(arr)):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr

print(selection_sort([29, 10, 14, 37]))   # [10, 14, 29, 37]
```

### Insertion sort (slide 22)
Like sorting playing cards: take the next card and slide it into the right spot in the sorted "hand". Worst O(n²), **best O(n)** (very fast on nearly-sorted data), space O(1).
```python
def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr

print(insertion_sort([7, 3, 9, 2]))   # [2, 3, 7, 9]
```

## 4. Recursion (slide 23)
A function that **calls itself**. Two rules: a **base case** (when to stop) and a **recursive case** (shrink the problem, move toward the base case). Calls go down the stack; answers come back up.
```python
def factorial(n):
    if n == 0:                    # base case
        return 1
    return n * factorial(n - 1)   # recursive call

print(factorial(4))   # 24 = 4 × 3 × 2 × 1 × 1
```

## 5. Divide & conquer: merge sort (slide 24)
Split the list in half until pieces have one item (already sorted), then **merge** sorted halves, always taking the smaller front item. Time **O(n log n)**, space O(n).
```python
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    return result + left[i:] + right[j:]

print(merge_sort([38, 27, 43, 3]))   # [3, 27, 38, 43]
```

## 6. Greedy (slide 25)
Pick the **locally best choice** now and never reconsider. Fast and simple but **not always optimal**: coins [4, 3, 1] for 6 → greedy 4+1+1 (3 coins), best 3+3 (2 coins). Also used in Dijkstra's shortest path and Huffman coding.
```python
def make_change(amount, coins):
    coins = sorted(coins, reverse=True)
    result = []
    for coin in coins:
        while amount >= coin:
            amount -= coin
            result.append(coin)
    return result

print(make_change(93, [50, 25, 10, 5, 1]))   # [50, 25, 10, 5, 1, 1, 1]
```

## 7. Dynamic programming (slide 26)
**Overlapping sub-problems + saved results (memoization).** Naive Fibonacci is O(2ⁿ) (fib(35) = 29,860,703 calls); with a memo dictionary it is O(n) (69 calls). Shortcut: `@lru_cache` from `functools`.
```python
memo = {}
def fib_fast(n):
    if n <= 1:
        return n
    if n not in memo:
        memo[n] = fib_fast(n - 1) + fib_fast(n - 2)
    return memo[n]

print(fib_fast(35))   # 9227465
```

## 8. Brute force and backtracking (slide 27)
- **Brute force:** try every possibility; simple, always correct, can be very slow (a 4-digit PIN = up to 10,000 tries).
- **Backtracking:** build a solution step by step: **choose → explore → un-choose** when a choice leads nowhere.
```python
def permute(items, current, results):
    if not items:
        results.append(current[:])
        return
    for i in range(len(items)):
        current.append(items[i])                 # choose
        permute(items[:i] + items[i + 1:], current, results)   # explore
        current.pop()                            # un-choose

results = []
permute([1, 2, 3], [], results)
print(len(results), results)   # 6 arrangements
```

## 9. Choosing an algorithm (slides 28–30)
| Problem looks like… | Try |
|---|---|
| find an item in a list | linear search (binary if sorted) |
| need things in order | `sorted()` or merge sort |
| repeats on smaller pieces | recursion / divide & conquer |
| local best choice gives best answer | greedy |
| same sub-problems solved again | dynamic programming |
| explore choices, undo dead ends | backtracking (brute force if small) |

Takeaways: **Big O shows how an algorithm scales, not how fast one run is**; choose the simplest algorithm that's fast enough. Practice tools: VisuAlgo, Python Tutor, HackerRank/LeetCode. Suggested practice: sum a list without `sum()`, count vowels, reverse a string, palindrome check, second largest, remove duplicates, two-sum, recursive binary search, merge two sorted lists, coin change DP, Tower of Hanoi, 4-Queens.
