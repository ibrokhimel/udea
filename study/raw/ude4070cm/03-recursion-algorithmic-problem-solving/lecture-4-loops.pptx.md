---
source_file: "UDE4070CM Fundamentals of Business Programming/03 Recursion & Algorithmic Problem Solving/lecture-4-loops.pptx"
module: "UDE4070CM Fundamentals of Business Programming"
week: "03 Recursion & Algorithmic Problem Solving"
type: pptx
info: "28 slides"
sha256: cbfe8903719ab4133995c30c5eb53a2aee38c1da79b3e6d4862fba566ff80d6e
---

# lecture-4-loops.pptx



### Slide 1

- PYTHON PROGRAMMING  ·  COURSE MODULE 4
- Loops
- while  ·  for & range()  ·  break / continue  ·  Nested Loops  ·  Accumulators
- >>> for i in range(3):
- ...     print(f"Lap {i}")
- Lap 0
- Lap 1
- Lap 2
- Continuing from Lecture 3: Conditionals & Control Flow
- Lecture 4

### Slide 2

- SESSION ROADMAP
- Today's Session
- Last Time
- Boolean expressions & comparisons
- if / elif / else
- and, or, not
- Truthy/falsy, ternary expr
- Today's Focus
- while loops
- for loops & range()
- break and continue
- Nested loops
- Accumulator pattern
- How We'll Learn It
- Live code-alongs
- Quick checks & predictions
- Hands-on exercises
- One paired mini-project
- PYTHON BASICS  •  LECTURE 4  •  LOOPS
- 02

### Slide 3

- WARM-UP
- BEFORE WE START
- If you had to print “Hello” 100 times,
- what's wrong with writing print() 100 times?
- Think back to why we used functions instead of copy-pasting in Lecture 2 — same idea applies here.
- A: Nothing, it's the simplest way
- B: It's tedious, error-prone, and hard to change later — we need repetition built into the language
- C: Python doesn't allow calling print() twice
- D: It would run slower than a loop
- Reveal: B — loops let a computer repeat work for us, reliably.
- PYTHON BASICS  •  LECTURE 4  •  LOOPS
- 03

### Slide 4

- THE MOTIVATION
- The Problem With Repeating Code
- We've already solved "don't repeat yourself" once, with functions.
- But what about repeating the same action many times in a row, like printing a countdown or checking every score in a class?
- A loop repeats a block of code automatically, either a fixed number of times or until a condition changes.
- # Without a loop — repetitive
- print("Lap 0")
- print("Lap 1")
- print("Lap 2")
- # ...and so on, up to Lap 99?
- # There has to be a better way.
- PYTHON BASICS  •  LECTURE 4  •  LOOPS
- 04

### Slide 5

- CONCEPT 1 OF 6
- The while Loop
- A while loop repeats its body as long as a condition stays True.
- Before each repetition, Python re-checks the condition — the loop stops the moment it becomes False.
- Something inside the loop must eventually make the condition False, or it never stops!
- while condition:
- count = 0
- while count < 3:
- print(f"Lap {count}")
- count = count + 1
- Lap 0
- Lap 1
- Lap 2
- PYTHON BASICS  •  LECTURE 4  •  LOOPS
- 05

### Slide 6

- QUICK CHECK
- 60-SECOND CHECK-IN
- Predict the Output
- n = 5
- while n > 0:
- print(n)
- n = n - 2
- ?
- Vote with fingers: 1, 2, or 3
- 1 — 5 4 3 2 1
- 2 — 5 3 1
- 3 — Runs forever
- Answer: 2 — n drops by 2 each time: 5, 3, 1, then -1 fails the check and the loop stops.
- PYTHON BASICS  •  LECTURE 4  •  LOOPS
- 06

### Slide 7

- TRY IT
- 3-MINUTE EXERCISE
- Exercise: Rocket Launch Countdown
- Write a while loop that counts down from 5 to 1, then prints "Liftoff!"
- Requirements
- Start a variable count at 5
- While count > 0: print count, then decrease it by 1
- After the loop ends, print "Liftoff!"
- Double-check: does your condition ever become False?
- count = 5
- while ____________:
- print(count)
- ____________
- print("Liftoff!")
- # Expected output:
- # 5 4 3 2 1 Liftoff!
- PYTHON BASICS  •  LECTURE 4  •  LOOPS
- 07

### Slide 8

- WATCH OUT
- A LOOP'S BIGGEST DANGER
- Infinite Loops
- If the condition never becomes False, the loop runs forever — an infinite loop.
- This is one of the most common beginner bugs: forgetting to update the variable the condition depends on.
- If your program seems frozen, this is often why. In most editors, Ctrl+C (or the stop button) interrupts it.
- # Danger: infinite loop!
- count = 0
- while count < 3:
- print(count)
- # forgot to update count!
- 0
- 0
- 0
- ... (forever)
- PYTHON BASICS  •  LECTURE 4  •  LOOPS
- 08

### Slide 9

- CONCEPT 2 OF 6
- The for Loop and range()
- When you know how many times to repeat, a for loop is usually cleaner than a while loop.
- range(n) generates the numbers 0, 1, 2, ... up to (but not including) n.
- No manual counting or updating needed — Python handles that for you.
- for i in range(3):
- print(f"Lap {i}")
- Lap 0
- Lap 1
- Lap 2
- # Same result as our while loop,
- # with far less bookkeeping.
- PYTHON BASICS  •  LECTURE 4  •  LOOPS
- 09

### Slide 10

- REFERENCE
- range(): Start, Stop, Step
- range(5)
- →
- 0, 1, 2, 3, 4
- range(2, 6)
- →
- 2, 3, 4, 5
- range(0, 10, 2)
- →
- 0, 2, 4, 6, 8
- range(5, 0, -1)
- →
- 5, 4, 3, 2, 1
- ⚠  stop is never included — range(5) stops at 4, not 5. This trips up many beginners.
- PYTHON BASICS  •  LECTURE 4  •  LOOPS
- 10

### Slide 11

- CHOOSING THE RIGHT TOOL
- while vs. for: Which One?
- Use for
- You know in advance how many times to repeat, or you're iterating over a known collection (a range, string, or list).
- for i in range(10):
- Use while
- You don't know in advance how many repetitions you'll need — you're repeating until some condition changes.
- while user_input != "quit":
- PYTHON BASICS  •  LECTURE 4  •  LOOPS
- 11

### Slide 12

- TRY IT
- 3-MINUTE EXERCISE
- Exercise: Multiplication Table
- Practice for loops and range() together.
- Requirements
- Print the 7-times table from 7×1 up to 7×10
- Use for i in range(1, 11):
- Print each line as an f-string: "7 x 1 = 7"
- for i in range(1, 11):
- ____________________
- # Expected output:
- # 7 x 1 = 7
- # 7 x 2 = 14
- # ...
- # 7 x 10 = 70
- PYTHON BASICS  •  LECTURE 4  •  LOOPS
- 12

### Slide 13

- CONCEPT 3 OF 6
- Looping Over Strings and Lists
- for can iterate directly over any sequence — not just range().
- Looping over a string gives you each character, one at a time.
- Looping over a list gives you each element, in order.
- for letter in "cat":
- print(letter)
- c
- a
- t
- for name in ["Aziz", "Dilnoza"]:
- print(f"Hi, {name}")
- Hi, Aziz
- Hi, Dilnoza
- PYTHON BASICS  •  LECTURE 4  •  LOOPS
- 13

### Slide 14

- MODERN PYTHON
- WHEN YOU NEED THE INDEX TOO
- enumerate(): Index and Value Together
- Sometimes you need both the position and the value while looping.
- Older style used range(len(list)) to get an index, then indexed back in — clunky and error-prone.
- enumerate() is the modern, Pythonic way: it hands you both directly.
- Older style:
- colors = ["red", "blue"]
- for i in range(len(colors)):
- print(i, colors[i])
- Modern style:
- for i, color in enumerate(colors):
- print(i, color)
- 0 red
- 1 blue
- PYTHON BASICS  •  LECTURE 4  •  LOOPS
- 14

### Slide 15

- QUICK CHECK
- 60-SECOND CHECK-IN
- Predict the Output
- total = 0
- for n in range(1, 5):
- total = total + n
- print(total)
- ?
- Vote with fingers: 1, 2, or 3
- 1 — 10
- 2 — 4
- 3 — 15
- Answer: 1 — range(1, 5) gives 1,2,3,4; their sum is 10.
- PYTHON BASICS  •  LECTURE 4  •  LOOPS
- 15

### Slide 16

- CONCEPT 4 OF 6
- The Accumulator Pattern
- A very common loop shape: start a variable at a starting value, then update it a little on every pass.
- Works for running totals, counts, products, or even building up a string.
- The pattern: initialize before the loop, update inside the loop.
- # Sum
- total = 0
- for n in [4, 8, 15, 16]:
- total += n
- # Count
- count = 0
- for n in [4, 8, 15, 16]:
- if n > 10:
- count += 1
- Note: total += n is shorthand for total = total + n.
- PYTHON BASICS  •  LECTURE 4  •  LOOPS
- 16

### Slide 17

- TRY IT
- 5-MINUTE EXERCISE
- Exercise: Average a List of Scores
- Use the accumulator pattern twice — once for a sum, once for a count.
- Requirements
- Given scores = [88, 92, 79, 95, 84]
- Loop through and accumulate a total
- Divide by len(scores) to get the average
- Print the average, rounded to 1 decimal
- scores = [88, 92, 79, 95, 84]
- total = 0
- for s in scores:
- ____________________
- average = ____________________
- print(round(average, 1))
- # Expected output: 87.6
- PYTHON BASICS  •  LECTURE 4  •  LOOPS
- 17

### Slide 18

- CONCEPT 5 OF 6
- break and continue
- break exits the loop immediately, skipping any remaining iterations entirely.
- continue skips the rest of the current iteration and jumps to the next one — the loop keeps going.
- Both work in while and for loops.
- for n in range(10):
- if n == 5:
- break
- print(n)
- # Prints 0 1 2 3 4, then stops
- for n in range(5):
- if n == 2:
- continue
- print(n)
- # Prints 0 1 3 4 (skips 2)
- PYTHON BASICS  •  LECTURE 4  •  LOOPS
- 18

### Slide 19

- TRY IT
- 5-MINUTE EXERCISE
- Exercise: First Match Search
- Use break to stop looking the moment you find what you need.
- Requirements
- Given numbers = [3, 7, 12, 9, 21, 4]
- Loop through and find the first number greater than 10
- Print it, then break immediately — don't keep scanning
- Bonus: use continue to skip odd numbers first
- numbers = [3, 7, 12, 9, 21, 4]
- for n in numbers:
- if ____________:
- print(n)
- ____________
- # Expected output: 12
- PYTHON BASICS  •  LECTURE 4  •  LOOPS
- 19

### Slide 20

- CONCEPT 6 OF 6
- Nested Loops
- A loop can live inside another loop — just like nested conditionals in Lecture 3.
- The inner loop runs completely, start to finish, for every single pass of the outer loop.
- Common for grids, tables, and comparing every pair of items.
- for row in range(3):
- for col in range(2):
- print(f"({row}, {col})")
- (0, 0)
- (0, 1)
- (1, 0)
- (1, 1)
- (2, 0)
- (2, 1)
- PYTHON BASICS  •  LECTURE 4  •  LOOPS
- 20

### Slide 21

- QUICK CHECK
- TRACE IT BY HAND
- How Many Times Does It Print?
- for i in range(4):
- for j in range(3):
- print("*", end="")
- ?
- Vote with fingers: 1, 2, or 3
- 1 — 7 times (4 + 3)
- 2 — 12 times (4 × 3)
- 3 — 3 times
- Answer: 2 — the inner loop runs 3 times for each of the 4 outer passes: 4 × 3 = 12.
- PYTHON BASICS  •  LECTURE 4  •  LOOPS
- 21

### Slide 22

- BRINGING IT TOGETHER
- Loops + Conditionals
- The real power shows up when you combine loops with the if statements from Lecture 3.
- This lets you filter, search, or react differently to each item as you go.
- This pattern — loop, then decide — is one of the most common shapes in real programs.
- numbers = [4, 15, 8, 23, 42, 7]
- evens = []
- for n in numbers:
- if n % 2 == 0:
- evens.append(n)
- print(evens)
- [4, 8, 42]
- PYTHON BASICS  •  LECTURE 4  •  LOOPS
- 22

### Slide 23

- DEBUGGING TIPS
- Common Loop Pitfalls
- !
- Off-by-one errors
- range(5) stops before 5. If you need to include the endpoint, use range(1, n+1).
- !
- Forgetting to update
- A while loop's condition variable must change inside the loop, or it never ends.
- !
- Wrong indentation
- A line indented outside the loop body only runs once, after the loop finishes.
- !
- Off-by-one in nested loops
- Double-check inner and outer ranges separately — mixing them up is easy.
- PYTHON BASICS  •  LECTURE 4  •  LOOPS
- 23

### Slide 24

- SNEAK PEEK
- A TASTE OF WHAT'S COMING
- List Comprehensions: A Compact Alternative
- The "filter evens" loop from earlier is such a common pattern that Python has a shorthand for it.
- A list comprehension builds a new list in a single, readable line.
- We'll dig into lists properly next lecture — for now, just recognize the shape when you see it.
- The loop version:
- evens = []
- for n in numbers:
- if n % 2 == 0:
- evens.append(n)
- The comprehension:
- evens = [n for n in numbers
- if n % 2 == 0]
- PYTHON BASICS  •  LECTURE 4  •  LOOPS
- 24

### Slide 25

- CHALLENGE
- PUTTING IT ALL TOGETHER
- 10-Minute Pair Challenge: FizzBuzz
- A classic exercise that combines everything from Lectures 1-4.
- Must use:
- Loop from 1 to 30 with for i in range(1, 31)
- If divisible by both 3 and 5: print "FizzBuzz"
- Else if divisible by 3 only: print "Fizz"
- Else if divisible by 5 only: print "Buzz"
- Otherwise: print the number itself
- for i in range(1, 31):
- if i % 15 == 0:
- print("FizzBuzz")
- elif i % 3 == 0:
- print("Fizz")
- elif i % 5 == 0:
- print("Buzz")
- else:
- print(i)
- PYTHON BASICS  •  LECTURE 4  •  LOOPS
- 25

### Slide 26

- RECAP 1 OF 2
- Summary: The Two Loops
- 1
- while
- Repeats while a condition is True
- You control the update yourself
- Great when repeat count is unknown
- 2
- for + range()
- Repeats a known number of times
- range(n) stops before n
- Handles counting for you
- 3
- for + sequence
- Iterates strings, lists directly
- enumerate() gives index + value
- No manual indexing needed
- PYTHON BASICS  •  LECTURE 4  •  LOOPS
- 26

### Slide 27

- RECAP 2 OF 2
- Summary: Controlling the Flow
- 1
- break / continue
- break exits the loop entirely
- continue skips to the next pass
- Both work in while and for
- 2
- Accumulator Pattern
- Initialize a variable before the loop
- Update it a little each pass
- Powers sums, counts, and more
- 3
- Combining Ideas
- Nest loops for grids & pairs
- Add conditionals to filter/react
- List comprehensions: a preview
- PYTHON BASICS  •  LECTURE 4  •  LOOPS
- 27

### Slide 28

- EXIT TICKET
- BEFORE YOU GO
- Write one loop you wrote today, and one thing that's still fuzzy about while vs. for.
- We covered today
- while loops and infinite loop risks
- for loops, range(), and enumerate()
- The accumulator pattern
- break and continue
- Nested loops & loops + conditionals
- Next Lecture
- Lists & Collections
- We'll dig into lists properly — indexing, slicing, methods, and the list comprehensions we previewed today.
- PYTHON BASICS  •  LECTURE 4  •  LOOPS
- 28