---
source_file: "UDE4070CM Fundamentals of Business Programming/02 Data Structures & Algorithmic Thinking/lecture-3-conditionals-control-flow.pptx"
module: "UDE4070CM Fundamentals of Business Programming"
week: "02 Data Structures & Algorithmic Thinking"
type: pptx
info: "28 slides"
sha256: b1bb394b5a6025f5009490654b007d51a8f6b2c39e418ef71e54fd09c6459e5f
---

# lecture-3-conditionals-control-flow.pptx



### Slide 1

- PYTHON PROGRAMMING  ·  COURSE MODULE 3
- Conditionals &
- Control Flow
- Boolean Expressions  ·  if / elif / else  ·  Logical Operators  ·  Nested Conditions
- >>> age = 20
- >>> if age >= 18:
- ...     print("Adult")
- Adult
- Continuing from Lecture 2: Functions — Part I
- Lecture 3

### Slide 2

- SESSION ROADMAP
- Today's Session
- Last Time
- Defining & calling functions
- Parameters, arguments, defaults
- return vs. print, and None
- Local scope
- Today's Focus
- Boolean expressions & comparisons
- if, if/else, if/elif/else
- Nested conditionals
- Logical operators: and, or, not
- Common pitfalls
- How We'll Learn It
- Live code-alongs
- Quick checks & predictions
- Hands-on exercises
- One paired mini-project
- PYTHON BASICS  •  LECTURE 3  •  CONDITIONALS & CONTROL FLOW
- 02

### Slide 3

- WARM-UP
- BEFORE WE START
- How does a program “decide” which
- code to run?
- Think of a real-life decision you made today with an “if this, then that” structure. Share with a neighbor.
- A: It picks code at random each time
- B: It checks a True/False condition and branches accordingly
- C: It runs every line no matter what
- D: It asks the user which line to run
- Reveal: B — conditionals let a program branch based on True/False conditions.
- PYTHON BASICS  •  LECTURE 3  •  CONDITIONALS & CONTROL FLOW
- 03

### Slide 4

- CONCEPT 1 OF 6
- Boolean Expressions
- A boolean expression evaluates to exactly one of two values: True or False.
- Comparison operators compare two values and produce a boolean result.
- These booleans are what conditionals use to decide which code to run.
- >>> 5 > 3
- True
- >>> 5 == 3
- False
- >>> "cat" == "cat"
- True
- >>> type(5 > 3)
- <class 'bool'>
- PYTHON BASICS  •  LECTURE 3  •  CONDITIONALS & CONTROL FLOW
- 04

### Slide 5

- REFERENCE
- Python's Comparison Operators
- ==
- Equal to
- !=
- Not equal to
- >
- Greater than
- <
- Less than
- >=
- Greater than or equal
- <=
- Less than or equal
- is
- Same object identity
- in
- Membership test
- ⚠  Common trap: = assigns a value, == compares two values. Mixing them up is one of the most frequent beginner bugs — more on this later.
- PYTHON BASICS  •  LECTURE 3  •  CONDITIONALS & CONTROL FLOW
- 05

### Slide 6

- TRY IT
- 60-SECOND EXERCISE
- Predict True or False
- Before running each line, write down True or False. Then check your work.
- >>> 10 != 10
- >>> 7 >= 7
- >>> "abc" == "abd"
- >>> 3 in [1, 2, 3]
- ?
- Your task
- Write your four guesses, then run each line for real.
- Which one, if any, surprised you? Discuss with a neighbor why.
- PYTHON BASICS  •  LECTURE 3  •  CONDITIONALS & CONTROL FLOW
- 06

### Slide 7

- CONCEPT 2 OF 6
- The if Statement
- An if statement runs a block of code only when its condition evaluates to True.
- If the condition is False, the indented block is simply skipped.
- Notice the colon and the indentation — both are required, just like in function definitions.
- if condition:
- age = 20
- if age >= 18:
- print("You can vote.")
- You can vote.
- # If age were 15, nothing
- # would print at all.
- PYTHON BASICS  •  LECTURE 3  •  CONDITIONALS & CONTROL FLOW
- 07

### Slide 8

- QUICK CHECK
- 60-SECOND CHECK-IN
- Predict the Output
- temp = 15
- if temp > 30:
- print("Hot")
- if temp < 20:
- print("Cool")
- ?
- Vote with fingers: 1, 2, or 3
- 1 — Prints nothing
- 2 — Prints only "Cool"
- 3 — Prints both "Hot" and "Cool"
- Answer: 2 — both ifs are checked independently; only the second condition is True.
- PYTHON BASICS  •  LECTURE 3  •  CONDITIONALS & CONTROL FLOW
- 08

### Slide 9

- CONCEPT 3 OF 6
- if / else: Two-Way Branching
- An else block runs whenever the if condition is False — exactly one of the two branches always executes.
- This guarantees your program handles both cases, instead of silently doing nothing.
- age = 15
- if age >= 18:
- print("You can vote.")
- else:
- print("Not yet.")
- Not yet.
- PYTHON BASICS  •  LECTURE 3  •  CONDITIONALS & CONTROL FLOW
- 09

### Slide 10

- TRY IT
- 3-MINUTE EXERCISE
- Exercise: Even or Odd?
- Combine what you know about functions (Lecture 2) with if/else.
- Requirements
- Write a function describe_number(n)
- Use the % operator to test divisibility by 2
- Return "even" or "odd" using if/else
- Call it with 2 different numbers and print the results
- def describe_number(n):
- if ____________:
- return "even"
- else:
- return "____"
- print(describe_number(7))
- # Expected output: odd
- PYTHON BASICS  •  LECTURE 3  •  CONDITIONALS & CONTROL FLOW
- 10

### Slide 11

- CONCEPT 4 OF 6
- if / elif / else: Multi-Way Branching
- elif (short for "else if") lets you check additional conditions in sequence.
- Python checks each condition top to bottom and runs the first one that's True — then skips the rest.
- The final else, if present, catches everything not covered above.
- score = 82
- if score >= 90:
- grade = "A"
- elif score >= 80:
- grade = "B"
- elif score >= 70:
- grade = "C"
- else:
- grade = "F"
- print(grade)
- B
- PYTHON BASICS  •  LECTURE 3  •  CONDITIONALS & CONTROL FLOW
- 11

### Slide 12

- CALLBACK
- REMEMBER THIS FROM LECTURE 2?
- Finishing letter_grade() For Real
- Last time, we previewed a rough version of letter_grade() before we knew elif.
- Now we can write it properly — clean, complete, and ordered from highest to lowest.
- Order matters: checking >= 90 before >= 80 is what makes this work correctly.
- def letter_grade(score):
- """Convert a numeric score
- to a letter grade."""
- if score >= 90:
- return "A"
- elif score >= 80:
- return "B"
- elif score >= 70:
- return "C"
- else:
- return "F"
- PYTHON BASICS  •  LECTURE 3  •  CONDITIONALS & CONTROL FLOW
- 12

### Slide 13

- TRY IT
- 5-MINUTE EXERCISE
- Exercise: Add a D Grade
- Extend letter_grade() from the previous slide to include a D range.
- Requirements
- 90+ → A,  80-89 → B,  70-79 → C
- 60-69 → D  (new!)
- Below 60 → F
- Test it with scores: 95, 83, 61, 40
- def letter_grade(score):
- if score >= 90:
- return "A"
- elif ____________:
- return "____"
- # ...continue the pattern
- for s in [95, 83, 61, 40]:
- print(s, letter_grade(s))
- PYTHON BASICS  •  LECTURE 3  •  CONDITIONALS & CONTROL FLOW
- 13

### Slide 14

- CONCEPT 5 OF 6
- Nested Conditionals
- An if statement can live inside another if (or else) block — this is called nesting.
- Nesting is useful when a second decision only makes sense after the first condition is already True.
- Watch your indentation carefully: it's what defines which block a line belongs to.
- age = 20
- has_id = True
- if age >= 18:
- if has_id:
- print("Entry allowed")
- else:
- print("Need ID")
- else:
- print("Too young")
- Entry allowed
- PYTHON BASICS  •  LECTURE 3  •  CONDITIONALS & CONTROL FLOW
- 14

### Slide 15

- QUICK CHECK
- NESTED OR FLAT?
- Same Logic, Two Ways
- Both snippets below check the same thing. Which is easier to read as it grows?
- # Nested
- if age >= 18:
- if has_id:
- allow()
- # Combined with 'and'
- if age >= 18 and has_id:
- allow()
- # We'll meet 'and' next!
- Both are valid — nested conditionals shine when each level needs its own else. We'll see the 'and' version shortly.
- PYTHON BASICS  •  LECTURE 3  •  CONDITIONALS & CONTROL FLOW
- 15

### Slide 16

- CONCEPT 6 OF 6
- Combining Conditions: and, or, not
- and — True only if both sides are True.
- or — True if at least one side is True.
- not — flips a boolean's value.
- These let you express complex conditions in a single, flat if statement.
- >>> age = 20; has_id = True
- >>> age >= 18 and has_id
- True
- >>> age < 18 or has_id
- True
- >>> not has_id
- False
- PYTHON BASICS  •  LECTURE 3  •  CONDITIONALS & CONTROL FLOW
- 16

### Slide 17

- REFERENCE
- Truth Tables for and / or
- and
- A
- B
- A and B
- True
- True
- True
- True
- False
- False
- False
- True
- False
- False
- False
- False
- or
- A
- B
- A or B
- True
- True
- True
- True
- False
- True
- False
- True
- True
- False
- False
- False
- PYTHON BASICS  •  LECTURE 3  •  CONDITIONALS & CONTROL FLOW
- 17

### Slide 18

- GOOD TO KNOW
- HOW PYTHON EVALUATES AND / OR
- Short-Circuit Evaluation
- Python stops evaluating as soon as the result is determined — it doesn't check every part.
- For and: if the first part is False, the whole thing is already False — the second part is never checked.
- For or: if the first part is True, the whole thing is already True — same idea.
- This is why x != 0 and 100 / x > 1 safely avoids a crash when x is 0 — the division is never reached.
- def noisy(label, value):
- print(f"checking {label}")
- return value
- >>> noisy("A", False) and noisy("B", True)
- checking A
- False
- # "B" was never checked!
- PYTHON BASICS  •  LECTURE 3  •  CONDITIONALS & CONTROL FLOW
- 18

### Slide 19

- TRY IT
- 5-MINUTE EXERCISE
- Exercise: Movie Ticket Eligibility
- Practice combining conditions with and / or / not.
- Requirements
- Write can_watch(age, with_guardian)
- A PG-13 movie needs age >= 13, OR any age if with_guardian is True
- Return True or False using one if/else and a logical operator
- Test: can_watch(10, True) and can_watch(10, False)
- def can_watch(age, with_guardian):
- if ____________________:
- return True
- else:
- return False
- print(can_watch(10, True))
- print(can_watch(10, False))
- # Expected: True then False
- PYTHON BASICS  •  LECTURE 3  •  CONDITIONALS & CONTROL FLOW
- 19

### Slide 20

- PYTHONIC STYLE
- BEYOND TRUE AND FALSE
- Truthy and Falsy Values
- In an if condition, Python doesn't require an actual bool — it converts other values automatically.
- Falsy values: 0, 0.0, "" (empty string), [] (empty list), None.
- Everything else counts as truthy, including non-empty strings, lists, and any nonzero number.
- Experienced Python code often writes if name: instead of if name != "": — it's considered more Pythonic.
- >>> name = ""
- >>> if name:
- ...     print("Has a name")
- ... else:
- ...     print("Empty!")
- Empty!
- >>> bool([]), bool([1]), bool(0)
- (False, True, False)
- PYTHON BASICS  •  LECTURE 3  •  CONDITIONALS & CONTROL FLOW
- 20

### Slide 21

- DEBUGGING TIP #1
- The Classic Trap: = vs. ==
- = assigns a value to a variable. == compares two values for equality.
- Good news: Python actually raises a SyntaxError if you accidentally write = inside an if — unlike some other languages, it won't silently do the wrong thing.
- Still, it's a very common typo to catch early when reading error messages.
- >>> x = 5
- >>> if x = 5:
- File "<stdin>", line 1
- if x = 5:
- SyntaxError: invalid syntax
- >>> if x == 5:
- ...     print("Match!")
- Match!
- PYTHON BASICS  •  LECTURE 3  •  CONDITIONALS & CONTROL FLOW
- 21

### Slide 22

- DEBUGGING TIP #2
- Indentation Isn't Optional
- Python uses indentation — not braces { } — to define which lines belong to a block.
- Mixing tabs and spaces, or indenting inconsistently, causes an IndentationError.
- Most editors (VS Code included) auto-indent for you — lean on that instead of typing spaces by hand.
- if x > 0:
- print("positive")
- print("oops")
- IndentationError: unexpected
- indent
- PYTHON BASICS  •  LECTURE 3  •  CONDITIONALS & CONTROL FLOW
- 22

### Slide 23

- MODERN PYTHON
- A COMPACT ALTERNATIVE
- The Conditional (Ternary) Expression
- For short either/or decisions, Python offers a one-line form: value_if_true if condition else value_if_false.
- This is an expression, not a statement — it produces a value you can assign or print directly.
- Use it for simple cases; fall back to full if/else when the logic gets more involved.
- Full if/else:
- if age >= 18:
- status = "adult"
- else:
- status = "minor"
- Ternary expression:
- status = "adult" if age >= 18 else "minor"
- PYTHON BASICS  •  LECTURE 3  •  CONDITIONALS & CONTROL FLOW
- 23

### Slide 24

- A CLEAN-CODE HABIT
- Guard Clauses: Return Early
- A guard clause checks for an invalid or edge case first and returns immediately, instead of nesting the "normal" logic inside an else.
- This keeps the main logic at the top level and easier to read, especially as functions grow.
- Combine this with what you learned about functions in Lecture 2!
- # Without a guard clause
- def safe_divide(a, b):
- if b != 0:
- return a / b
- else:
- return None
- # With a guard clause
- def safe_divide(a, b):
- if b == 0:
- return None
- return a / b
- PYTHON BASICS  •  LECTURE 3  •  CONDITIONALS & CONTROL FLOW
- 24

### Slide 25

- CHALLENGE
- PUTTING IT ALL TOGETHER
- 10-Minute Pair Challenge: Triangle Classifier
- Write a function that takes three side lengths and classifies the triangle they form.
- Must use:
- def classify_triangle(a, b, c) with a docstring
- A guard clause: if any side <= 0, return "invalid"
- elif chain: "equilateral" (all equal), "isosceles" (exactly two equal), else "scalene"
- return, not print, inside the function
- Test with (3,3,3), (3,3,5), and (3,4,5)
- def classify_triangle(a, b, c):
- if a <= 0 or b <= 0 or c <= 0:
- return "invalid"
- if a == b == c:
- return "equilateral"
- elif a == b or b == c or a == c:
- return "isosceles"
- else:
- return "scalene"
- PYTHON BASICS  •  LECTURE 3  •  CONDITIONALS & CONTROL FLOW
- 25

### Slide 26

- RECAP 1 OF 2
- Summary: Branching Basics
- 1
- Booleans
- Comparisons produce True/False
- == compares, = assigns
- Booleans drive every conditional
- 2
- if / elif / else
- if runs code only when True
- elif adds more branches
- First True branch wins, rest skipped
- 3
- Nesting
- An if can live inside another
- Indentation defines the blocks
- Combine with and/or when possible
- PYTHON BASICS  •  LECTURE 3  •  CONDITIONALS & CONTROL FLOW
- 26

### Slide 27

- RECAP 2 OF 2
- Summary: Writing It Well
- 1
- Logical Operators
- and, or, not combine conditions
- Short-circuit: stops once decided
- Truthy/falsy values work in if too
- 2
- Common Pitfalls
- = vs == (Python catches this one)
- Indentation defines every block
- Order matters in elif chains
- 3
- Style
- Ternary expr for short either/or
- Guard clauses keep code flat
- Prefer readability over cleverness
- PYTHON BASICS  •  LECTURE 3  •  CONDITIONALS & CONTROL FLOW
- 27

### Slide 28

- EXIT TICKET
- BEFORE YOU GO
- Write one if/elif/else you wrote today, and one thing that's still fuzzy about and/or.
- We covered today
- Boolean expressions & comparisons
- if, if/else, if/elif/else
- Nested conditionals
- and, or, not, and short-circuiting
- Truthy/falsy, ternary expr, guard clauses
- Next Lecture
- Loops — while and for
- We'll use conditionals inside loops to repeat work — checking every score in a class list, not just one.
- PYTHON BASICS  •  LECTURE 3  •  CONDITIONALS & CONTROL FLOW
- 28