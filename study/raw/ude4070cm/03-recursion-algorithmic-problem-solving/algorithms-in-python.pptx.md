---
source_file: "UDE4070CM Fundamentals of Business Programming/03 Recursion & Algorithmic Problem Solving/algorithms_in_python.pptx"
module: "UDE4070CM Fundamentals of Business Programming"
week: "03 Recursion & Algorithmic Problem Solving"
type: pptx
info: "27 slides"
sha256: ec684cde4321a13f98d9962f9a125f1d4a134f8453764b37a82c1bd8d09630f7
---

# algorithms_in_python.pptx



### Slide 1

- PYTHON PROGRAMMING
- Thinking in
- Algorithms
- A beginner-friendly guide to the algorithmic approach and the most important algorithms, with Python code you can run.
- Concepts
- Visuals
- Runnable code
- make_sandwich.py
- # An algorithm is a recipe
- # An algorithm is a step-by-step procedure
- def make_sandwich(bread, filling):
- step1 = "Take two slices of bread"
- step2 = "Add the filling"
- step3 = "Place the second slice on top"
- return "Sandwich is ready!"

> Notes: Welcome the class. Goal of this session: understand what an algorithm is, how to think about solving problems step by step, and meet the most important algorithm families with small Python examples. No prior algorithm knowledge is needed.

### Slide 2

- ROADMAP
- What we will learn today
- 2
- 01
- Fundamentals
- What an algorithm is, how to think algorithmically, and how to plan with pseudocode and flowcharts.
- Slides 3–11
- 02
- Efficiency
- How to measure speed and memory using time complexity and Big O notation.
- Slides 12–14
- 03
- Types of algorithms
- Searching, sorting, recursion, divide & conquer, greedy, dynamic programming and backtracking.
- Slides 15–27
- 04
- Wrap-up
- Choosing the right algorithm, practice problems and key takeaways.
- Slides 28–30

> Notes: Give the class the big picture: four parts. Part 3 is the longest because it contains the algorithm families with code.

### Slide 3

- PART 1 · FUNDAMENTALS
- What is an algorithm?
- 3
- An algorithm is a finite, step-by-step set of instructions that solves a problem or completes a task.
- INPUT
- In cooking: the ingredients
- In Python: the data we give it, like a list of numbers
- PROCESS
- In cooking: the cooking steps
- In Python: the steps: loops and conditions
- OUTPUT
- In cooking: the finished dish
- In Python: the result, like the largest number

> Notes: Use the recipe analogy. A recipe takes ingredients (input), follows steps (process) and produces a dish (output). An algorithm is exactly the same idea, but for data.

### Slide 4

- PART 1 · FUNDAMENTALS
- Algorithms are everywhere
- 4
- You already use algorithms every day.
- Whenever an app finds, orders or recommends something, an algorithm is doing the work. Learning algorithms means learning how those apps think.
- Maps & navigation
- Finds the fastest route between two places.
- SHORTEST-PATH ALGORITHM
- Search engines
- Looks through billions of pages to find matches in milliseconds.
- SEARCHING
- Music playlists
- Sorts songs by name, artist or date added.
- SORTING
- Online shopping
- Suggests products by spotting patterns in what people buy.
- RECOMMENDATION

> Notes: Ask students to name apps they use daily. Connect each to the type of algorithm behind it. This previews the algorithm families later in the deck.

### Slide 5

- PART 1 · FUNDAMENTALS
- What makes a good algorithm?
- 5
- Input
- Takes zero or more clearly defined inputs.
- Output
- Produces at least one result.
- Definiteness
- Every step is precise and unambiguous.
- Finiteness
- It must finish after a limited number of steps.
- Effectiveness
- Each step is simple enough to actually be carried out.
- QUICK CHECK
- Is it an algorithm?
- Find the largest number in a list
- Has input and output, and ends. Yes!
- Keep adding 1 to a number, forever
- Never ends, so it fails finiteness.
- Make the result taste good
- Too vague, so it fails definiteness.

> Notes: Five properties. Use the quick-check panel to test understanding: ask which property each bad example breaks.

### Slide 6

- PART 1 · FUNDAMENTALS
- Thinking like an algorithm designer
- 6
- Four habits that turn a problem into an algorithm. Running example: find the tallest student in a class.
- 1
- Decomposition
- Break a big problem into smaller, easier pieces.
- Example
- Check the students one at a time.
- 2
- Pattern recognition
- Spot similarities and repeated steps.
- Example
- Every check is the same: taller than the best so far?
- 3
- Abstraction
- Ignore details that do not matter.
- Example
- Names and ages do not matter, only heights.
- 4
- Algorithm design
- Write clear, ordered steps that solve it.
- Example
- Remember the tallest; update when someone is taller.

> Notes: Four habits of mind (computational thinking). Walk through the running example: find the tallest student in a class.

### Slide 7

- PART 1 · FUNDAMENTALS
- A 5-step problem-solving approach
- 7
- 1
- Understand
- What goes in? What should come out?
- In: list of numbers. Out: the biggest one.
- 2
- Plan
- Write the steps in plain English or pseudocode.
- Remember the first number, compare the rest.
- 3
- Code
- Translate the plan into Python.
- A for loop with an if statement.
- 4
- Test
- Try normal, edge and empty cases.
- [5]  ·  [-1, -7]  ·  [3, 3, 3]
- 5
- Improve
- Can it be faster, shorter or clearer?
- Or simply use Python's max().
- Tip: if you cannot explain the steps in plain words, you are not ready to write the code yet.

> Notes: This is the workflow to reinforce all course long. The example column uses the problem: find the largest number in a list. Stress that planning happens before coding.

### Slide 8

- PART 1 · FUNDAMENTALS
- One algorithm, three ways to write it
- 8
- Task: decide whether a number is even or odd.
- Plain English
- Anyone can read it
- Pseudocode
- Structured, language-free
- Python
- Runs on a computer
- 1. Get a number.
- 2. Divide it by 2 and look at the remainder.
- 3. If the remainder is 0, it is even.
- 4. Otherwise, it is odd.
- INPUT n
- IF n MOD 2 = 0 THEN
- PRINT "Even"
- ELSE
- PRINT "Odd"
- n = int(input())
- if n % 2 == 0:
- print("Even")
- else:
- print("Odd")

> Notes: Same algorithm, three representations. Beginners should start with plain English, move to pseudocode, then finish with Python. A flowchart (next slide) is a fourth, visual way.

### Slide 9

- PART 1 · FUNDAMENTALS
- Flowcharts: algorithms as pictures
- 9
- THE FIVE SYMBOLS
- Start / End
- begins or ends the flow
- Input / Output
- read or show data
- Process
- do a calculation or action
- Decision
- a yes / no question
- Arrow
- shows the order of steps
- Start
- Read number n
- n % 2 == 0 ?
- Yes
- No
- Print "Even"
- Print "Odd"
- End

> Notes: Introduce the five basic symbols on the left, then trace the even/odd algorithm on the right. Let students say the path for n = 7 and n = 10.

### Slide 10

- PART 1 · FUNDAMENTALS
- From pseudocode to Python
- 10
- Task: find the largest number in a list.
- PSEUDOCODE
- SET largest = first number
- FOR each number n IN list
- IF n > largest
- SET largest = n
- RETURN largest
- find_max.py
- def find_max(numbers):
- largest = numbers[0]
- for n in numbers:
- if n > largest:
- largest = n
- return largest
- print(find_max([4, 9, 2, 7]))  # 9
- Trace it with [4, 9, 2, 7]
- n = 4
- 4 > 4? No. Stays 4
- n = 9
- 9 > 4? Yes. largest = 9
- n = 2
- 2 > 9? No. Stays 9
- n = 7
- 7 > 9? No. Stays 9
- Result
- returns 9

> Notes: Show that each pseudocode line maps to one line of Python. Then trace the list [4, 9, 2, 7] slowly: the value of largest only changes when a bigger number is found.

### Slide 11

- PART 1 · FUNDAMENTALS
- Python tools every algorithm uses
- 11
- Variables
- Store a value under a name
- largest = 0
- Conditions
- Make decisions
- if n > largest:
- largest = n
- Loops
- Repeat steps
- for n in numbers:
- print(n)
- Functions
- Package steps for reuse
- def square(x):
- return x * x
- Lists
- Hold many values in order
- nums = [4, 9, 2]
- nums[0]   # 4
- Operators
- Calculate and compare
- 7 // 2   # 3
- 7 % 2    # 1

> Notes: Quick refresher of the six Python features used in every algorithm in this deck. Point out // (floor division) and % (remainder): binary search and even/odd checks use them.

### Slide 12

- PART 3 · TYPES OF ALGORITHMS
- The 8 algorithm families
- 15
- SLIDES 16–18
- Searching
- Find an item in a collection.
- SLIDES 19–22
- Sorting
- Arrange items in order.
- SLIDE 23
- Recursion
- A function that calls itself on a smaller problem.
- SLIDE 24
- Divide & Conquer
- Split, solve the pieces, combine the answers.
- SLIDE 25
- Greedy
- Take the best choice available right now.
- SLIDE 26
- Dynamic Programming
- Remember sub-answers so work is never repeated.
- SLIDE 27
- Backtracking
- Try a path, and undo it if it fails.
- SLIDE 27
- Brute Force
- Try every possibility until one works.

> Notes: This is the map for the next 12 slides. Each tile shows where that family is covered. Brute force and backtracking share one slide.

### Slide 13

- PART 3 · SEARCHING
- Linear search
- 16
- Check every item one by one, from the start, until you find the target.
- Target: 5
- index 0
- index 1
- index 2
- index 3
- index 4
- 7
- 3
- 9
- 5
- 1
- no
- no
- no
- found!
- not needed
- BEST CASE
- O(1)
- WORST CASE
- O(n)
- LIST MUST BE
- any order
- linear_search.py
- def linear_search(items, target):
- for i in range(len(items)):
- if items[i] == target:
- return i      # found
- return -1             # not found
- print(linear_search([7, 3, 9, 5, 1], 5))  # 3
- WHEN TO USE IT
- The list is small or unsorted
- You only search once
- Simplicity matters most

> Notes: Walk through the example: we look for 5 in [7, 3, 9, 5, 1]. Three mismatches, then a match at index 3. The last cell is never checked because we stop as soon as we find it.

### Slide 14

- PART 3 · SEARCHING
- Binary search: halve the problem
- 17
- Requirement: the list must be sorted. Look at the middle item, then throw away the half that cannot contain the target.
- Target: 23
- 2
- 5
- 8
- 12
- 16
- 23
- 38
- 56
- 72
- 91
- low
- high
- Step 1  Middle is 16. 23 is bigger, so keep the right half.
- 2
- 5
- 8
- 12
- 16
- 23
- 38
- 56
- 72
- 91
- low
- high
- Step 2  Middle is 56. 23 is smaller, so keep the left half.
- 2
- 5
- 8
- 12
- 16
- 23
- 38
- 56
- 72
- 91
- low
- high
- Step 3  Middle is 23. Found it!
- Middle item
- Still in play
- Discarded
- 10 items: 3 steps.  1,000,000 items: about 20 steps.

> Notes: Compare to the number guessing game: guess the middle, then ask higher or lower. Requirement: the list MUST be sorted. Point out that 10 items need only 3 steps here, and 1,000,000 items need about 20.

### Slide 15

- PART 3 · SEARCHING
- Binary search in Python
- 18
- binary_search.py
- def binary_search(items, target):
- low, high = 0, len(items) - 1
- while low <= high:
- mid = (low + high) // 2
- if items[mid] == target:
- return mid            # found
- elif items[mid] < target:
- low = mid + 1         # go right
- else:
- high = mid - 1        # go left
- return -1                     # not found
- 1
- Track the range
- low and high mark the part of the list still in play.
- 2
- Find the middle
- mid = (low + high) // 2. The // rounds down to a whole index.
- 3
- Drop half
- Compare items[mid] with the target, then move low or high.
- TIME
- O(log n)
- SPACE
- O(1)
- Pro tip: Python's built-in bisect module already does this for you.

> Notes: Explain low, high and mid. Emphasise that each loop iteration halves the search range. The // operator is floor division, so mid is always a whole index.

### Slide 16

- PART 3 · SORTING
- Sorting: putting things in order
- 19
- BEFORE: UNSORTED
- 5
- 2
- 8
- 1
- 7
- 3
- AFTER: SORTED
- 1
- 2
- 3
- 5
- 7
- 8
- Why sort?
- Faster searching: binary search needs sorted data
- Easier for people to read and compare
- A building block for many other algorithms
| Algorithm | Worst time | Idea |
| Bubble | O(n²) | Swap neighbours |
| Selection | O(n²) | Pick the smallest |
| Insertion | O(n²) | Insert into place |
| Merge | O(n log n) | Divide and merge |
| sorted() | O(n log n) | Python built-in |

> Notes: Sorting is a foundation for many other algorithms, including binary search. The table previews the four algorithms we will implement plus Python built-in sorted().

### Slide 17

- PART 3 · SORTING
- Bubble sort
- 20
- Compare neighbours and swap them if they are in the wrong order. The biggest value bubbles to the end.
- 5 > 3, so swap
- 5
- 3
- 8
- 1
- 5 < 8, so keep
- 3
- 5
- 8
- 1
- 8 > 1, so swap
- 3
- 5
- 8
- 1
- End of pass 1: 8 is in place
- 3
- 5
- 1
- 8
- bubble_sort.py
- def bubble_sort(arr):
- n = len(arr)
- for i in range(n - 1):
- for j in range(n - 1 - i):
- if arr[j] > arr[j+1]:
- arr[j], arr[j+1] = arr[j+1], arr[j]
- return arr
- TIME
- O(n²)
- SPACE
- O(1)
- BEST FOR
- learning

> Notes: Show one full pass: compare neighbours, swap when the left one is bigger. After pass 1 the largest value (8) has bubbled to the end. Repeat the pass on the remaining items until nothing swaps.

### Slide 18

- PART 3 · SORTING
- Selection sort
- 21
- Find the smallest item in the unsorted part and swap it to the front. Yellow = smallest found, green = sorted.
- selection_sort.py
- def selection_sort(arr):
- for i in range(len(arr)):
- min_idx = i
- for j in range(i + 1, len(arr)):
- if arr[j] < arr[min_idx]:
- min_idx = j
- arr[i], arr[min_idx] = arr[min_idx], arr[i]
- return arr
- TIME
- O(n²)
- SPACE
- O(1)
- SWAPS
- at most n
- Start: smallest is 10
- 29
- 10
- 14
- 37
- After pass 1. Next smallest: 14
- 10
- 29
- 14
- 37
- After pass 2. Next smallest: 29 (already there)
- 10
- 14
- 29
- 37
- Sorted!
- 10
- 14
- 29
- 37

> Notes: Yellow marks the current smallest value in the unsorted part; green marks the sorted part. Each pass selects one value and places it permanently.

### Slide 19

- PART 3 · SORTING
- Insertion sort
- 22
- Like sorting playing cards in your hand: pick up one card and slide it into the right spot.
- Start: [7] counts as sorted
- 7
- 3
- 9
- 2
- Insert 3 before 7
- 3
- 7
- 9
- 2
- Insert 9: already in place
- 3
- 7
- 9
- 2
- Insert 2 at the front. Done!
- 2
- 3
- 7
- 9
- green = sorted hand
- insertion_sort.py
- def insertion_sort(arr):
- for i in range(1, len(arr)):
- key = arr[i]
- j = i - 1
- while j >= 0 and arr[j] > key:
- arr[j + 1] = arr[j]
- j -= 1
- arr[j + 1] = key
- return arr
- WORST
- O(n²)
- BEST
- O(n)
- SPACE
- O(1)

> Notes: Use the card-hand analogy: you hold a sorted hand and insert each new card in the right spot. Green cells are the sorted hand. Insertion sort is very fast on nearly-sorted data.

### Slide 20

- PART 3 · RECURSION
- Recursion: a function that calls itself
- 23
- factorial.py
- def factorial(n):
- if n == 0:                    # base case
- return 1
- return n * factorial(n - 1)   # recursive call
- print(factorial(4))   # 24
- Base case
- When to stop. Here: n == 0 returns 1.
- Recursive case
- Shrink the problem and call again with n - 1.
- How factorial(4) unfolds
- factorial(4) = 4 × factorial(3)
- returns 24
- factorial(3) = 3 × factorial(2)
- returns 6
- factorial(2) = 2 × factorial(1)
- returns 2
- factorial(1) = 1 × factorial(0)
- returns 1
- factorial(0) = 1  (base case)
- returns 1
- Calls go down the stack; answers come back up.

> Notes: Two rules: a base case that stops the recursion, and a recursive case that moves closer to the base case. Trace factorial(4) using the stack on the right: calls go down, answers come back up.

### Slide 21

- PART 3 · DIVIDE & CONQUER
- Divide & conquer: merge sort
- 24
- Divide the list in half, sort each half, then merge the two sorted halves.
- Divide
- 38
- 27
- 43
- 3
- Divide
- 38
- 27
- 43
- 3
- One item each
- 38
- 27
- 43
- 3
- Merge
- 27
- 38
- 3
- 43
- Merge
- 3
- 27
- 38
- 43
- Time O(n log n)   ·   Space O(n)   ·   Far faster than O(n²) sorts on big lists
- merge_sort.py
- def merge_sort(arr):
- if len(arr) <= 1:
- return arr
- mid = len(arr) // 2
- left = merge_sort(arr[:mid])
- right = merge_sort(arr[mid:])
- return merge(left, right)
- def merge(left, right):
- result = []
- i = j = 0
- while i < len(left) and j < len(right):
- if left[i] <= right[j]:
- result.append(left[i])
- i += 1
- else:
- result.append(right[j])
- j += 1
- return result + left[i:] + right[j:]

> Notes: Divide: keep splitting until each piece has one item (already sorted). Conquer and combine: merge sorted pieces back together, always taking the smaller front item. This gives O(n log n).

### Slide 22

- PART 3 · GREEDY
- Greedy algorithms: best choice right now
- 25
- make_change.py
- def make_change(amount, coins):
- coins = sorted(coins, reverse=True)
- result = []
- for coin in coins:
- while amount >= coin:
- amount -= coin
- result.append(coin)
- return result
- print(make_change(93, [50, 25, 10, 5, 1]))
- # [50, 25, 10, 5, 1, 1, 1]
- Change for 93:
- 50
- 25
- 10
- 5
- 1
- 1
- 1
- THE GREEDY IDEA
- Pick the largest coin that still fits. Never go back and change a choice. Fast and simple.
- Also used in: Dijkstra's shortest path, Huffman coding
- Greedy is not always optimal
- Coins [4, 3, 1], make 6:
- Greedy: 4 + 1 + 1 = 3 coins
- Best: 3 + 3 = 2 coins
- Always check that greedy is valid for your problem.

> Notes: Greedy = at each step choose the locally best option and never reconsider. It is fast and simple, but only correct for some problems. Show the counter-example with coins [4, 3, 1].

### Slide 23

- PART 3 · DYNAMIC PROGRAMMING
- Dynamic programming: remember answers
- 26
- fibonacci.py
- # Slow: repeats the same work
- def fib_slow(n):
- if n <= 1:
- return n
- return fib_slow(n - 1) + fib_slow(n - 2)
- # Fast: remember results (memoization)
- memo = {}
- def fib_fast(n):
- if n <= 1:
- return n
- if n not in memo:
- memo[n] = fib_fast(n - 1) + fib_fast(n - 2)
- return memo[n]
- Shortcut: put @lru_cache (from functools) above a function to memoize it automatically.
- How many calls does fib(35) need?
- fib_slow · O(2ⁿ)
- 29,860,703
- function calls
- fib_fast · O(n)
- 69
- function calls
- Overlapping sub-problems + saved results.

> Notes: Naive Fibonacci recomputes the same sub-problems again and again (about 30 million calls for fib(35)). Storing results in a dictionary (memoization) cuts that to 69 calls. That is the core idea of DP.

### Slide 24

- PART 3 · BACKTRACKING & BRUTE FORCE
- Try, undo, try again
- 27
- Brute force
- Try every possibility until one works. Simple and always correct, but can be very slow.
- Example: guessing a 4-digit PIN means up to 10,000 tries.
- Backtracking
- Build a solution step by step. If a choice leads nowhere, undo it and try the next one.
- Choose
- Explore
- Un-choose
- permutations.py
- def permute(items, current, results):
- if not items:                     # all placed
- results.append(current[:])
- return
- for i in range(len(items)):
- current.append(items[i])      # choose
- rest = items[:i] + items[i + 1:]
- permute(rest, current, results)   # explore
- current.pop()                 # un-choose
- results = []
- permute([1, 2, 3], [], results)
- print(len(results))   # 6
- ALL 6 ARRANGEMENTS
- [1,2,3] [1,3,2] [2,1,3] [2,3,1] [3,1,2] [3,2,1]

> Notes: Brute force tries everything. Backtracking is smarter: it builds a solution step by step (choose), goes deeper (explore) and undoes a choice when needed (un-choose). The permutation example shows the pattern; real puzzles add checks to skip bad choices early.

### Slide 25

- PART 4 · WRAP-UP
- Which algorithm should I use?
- 28
- IF YOUR PROBLEM LOOKS LIKE…
- …TRY
- I need to find an item in a list
- Linear search, or binary search if sorted
- I need things in order
- Python's sorted(), or merge sort
- The problem repeats on smaller pieces
- Recursion / divide & conquer
- A locally best choice leads to the best answer
- Greedy
- The same sub-problems keep being solved again
- Dynamic programming
- I must explore choices and undo dead ends
- Backtracking (brute force if small)

> Notes: A decision guide. Real problems often mix approaches. When in doubt, start with the simplest approach that is fast enough, then improve if needed.

### Slide 26

- PART 4 · WRAP-UP
- Practice makes algorithms click
- 29
- Beginner
- Sum a list without using sum()
- Count the vowels in a string
- Reverse a string
- Check whether a word is a palindrome
- Intermediate
- Find the second largest number
- Remove duplicates from a list
- Two-sum: find a pair that hits a target
- Write binary search using recursion
- Challenge
- Merge two sorted lists
- Coin change using dynamic programming
- Tower of Hanoi with recursion
- Solve 4-Queens with backtracking
- Workflow: pseudocode  →  Python  →  test edge cases  →  improve

> Notes: Suggest students pick two problems per level. Remind them to write pseudocode first, then Python, then test with edge cases (empty list, one item, duplicates).

### Slide 27

- PART 4 · WRAP-UP
- Key takeaways
- 30
- An algorithm is a clear, finite set of steps that turns input into output.
- Plan first: understand, pseudocode, Python, test, improve.
- Big O shows how an algorithm scales, not how fast one run is.
- Know the families: searching, sorting, recursion, divide & conquer, greedy, DP, backtracking.
- Choose the simplest algorithm that is fast enough.
- EXPLORE NEXT
- VisuAlgo
- visualgo.net
- Animated algorithm visualizations
- Python Tutor
- pythontutor.com
- Step through code line by line
- HackerRank / LeetCode
- hackerrank.com · leetcode.com
- Practice problems by level
- Questions?

> Notes: Recap the five points, then point students to the practice tools. Invite questions.