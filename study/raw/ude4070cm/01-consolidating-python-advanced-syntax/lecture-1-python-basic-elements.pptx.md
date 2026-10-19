---
source_file: "UDE4070CM Fundamentals of Business Programming/01 Consolidating Python & Advanced Syntax/lecture-1-python-basic-elements.pptx"
module: "UDE4070CM Fundamentals of Business Programming"
week: "01 Consolidating Python & Advanced Syntax"
type: pptx
info: "30 slides"
sha256: 01c2ab2cf8c424226c50a9bbcd137ae190266066aa8cf28b4738406355ff1bb8
---

# lecture-1-python-basic-elements.pptx



### Slide 1

- PYTHON PROGRAMMING  ·  COURSE MODULE 1
- Basic Elements of
- Python Programs
- Literals  ·  Variables  ·  Input  ·  Type Conversion  ·  Identifiers  ·  Expressions
- >>> print("Hello, world!")
- Hello, world!
- >>> _
- Updated for modern Python 3 practice  ·  Interactive edition
- Lecture 1

### Slide 2

- SESSION ROADMAP
- Today's Session
- Today's Focus
- Literals & variables
- Getting input from users
- Datatype conversion
- Identifiers & naming rules
- Expressions & operators
- How We'll Learn It
- Live code-alongs you can type too
- Quick checks & predict-the-output
- Short hands-on exercises
- One paired mini-challenge
- PYTHON BASICS  •  LECTURE 1 (REVISED)
- 02

### Slide 3

- WARM-UP
- BEFORE WE START
- What do you think a “variable” is?
- Turn to a neighbor, agree on a one-sentence guess, then raise your hand and we'll compare answers before revealing the real definition.
- A: A box that holds one value forever
- B: A name that refers to a value, which can change
- C: A type of Python function
- D: A synonym for a literal
- Reveal: it's B — hold that thought, we'll prove it with code in a minute.
- PYTHON BASICS  •  LECTURE 1 (REVISED)
- 03

### Slide 4

- CONCEPT 1 OF 5
- Literals
- A literal is a value written directly into your code — Python doesn't need to compute it, it just is what it is.
- "Hello" and "Programming is fun!" are textual literals (strings).
- 3 and 2.3 are numeric literals — an integer and a float.
- >>> print("Hello")
- Hello
- >>> print("Programming is fun!")
- Programming is fun!
- >>> print(3)
- 3
- >>> print(2.3)
- 2.3
- str            int          float
- PYTHON BASICS  •  LECTURE 1 (REVISED)
- 04

### Slide 5

- TRY IT
- 60-SECOND EXERCISE
- Spot the Literal Type
- Open a Python shell (or replit.com / trinket.io) and predict the type before you run each line.
- >>> print(42)
- >>> print("42")
- >>> print(4.2)
- >>> print(True)
- ?
- Your task
- For each line, write down: is the value an int, a str, a float, or a bool — before running it.
- Then run it for real. Which one surprised you? Compare with a neighbor.
- PYTHON BASICS  •  LECTURE 1 (REVISED)
- 05

### Slide 6

- CONCEPT 2 OF 5
- Simple Assignment Statements
- A literal indicates a specific value, which can be assigned to a variable using the equal sign ( = ).
- x is a variable and 2 is the value stored in it.
- Because x can later be assigned a different value, we call it a variable — not a constant.
- >>> x = 2
- >>> print(x)
- 2
- >>> x = 2.3
- >>> print(x)
- 2.3
- PYTHON BASICS  •  LECTURE 1 (REVISED)
- 06

### Slide 7

- MENTAL MODEL #1
- Assignment: The “Box” View
- A simple mental model: when a variable is reassigned, its old value is replaced inside the same box.
- BEFORE:  x = 2
- 2
- x
- x = 2.3
- AFTER:  x = 2.3
- 2.3
- x
- >>> x = 2
- >>> print(x)
- 2
- >>> x = 2.3
- >>> print(x)
- 2.3
- PYTHON BASICS  •  LECTURE 1 (REVISED)
- 07

### Slide 8

- MENTAL MODEL #2 — THE REAL PICTURE
- Variables Are References, Not Boxes
- Python's real model is slightly different: values live somewhere in memory, and a variable is a name that refers (points) to a value.
- Reassigning x doesn't overwrite 2 — it points x at a new value, 2.3, elsewhere in memory.
- ?
- Predict before we reveal: what happens to the old value 2 once nothing points to it?
- x
- 2
- 2.3
- old link (broken after reassignment)
- new reference after  x = 2.3
- PYTHON BASICS  •  LECTURE 1 (REVISED)
- 08

### Slide 9

- BEHIND THE SCENES
- Garbage Collection
- Good news: as a Python programmer, you never manage memory by hand.
- When a value has no more references pointing to it (like our orphaned 2), Python automatically frees that memory.
- This automatic cleanup process is called garbage collection — one less thing to worry about compared to lower-level languages.
- 2
- unreferenced
- ♻
- reclaimed by the
- garbage collector
- 2.3
- x
- PYTHON BASICS  •  LECTURE 1 (REVISED)
- 09

### Slide 10

- QUICK CHECK
- 60-SECOND CHECK-IN
- Predict the Output
- >>> a = 5
- >>> b = a
- >>> a = 9
- >>> print(b)
- ?
- Vote with fingers: 1, 2, or 3
- 1 — b prints 5
- 2 — b prints 9
- 3 — this raises an error
- Answer: 1 (b prints 5) — b copied the reference to 5 at that moment; reassigning a doesn't change b.
- PYTHON BASICS  •  LECTURE 1 (REVISED)
- 10

### Slide 11

- CONCEPT 3 OF 5
- Getting Input From Users
- So far, every value came from us as programmers. How do we let a user type something in?
- Python's built-in input() function pauses the program, shows a prompt, and waits for the user to type text and press Enter.
- The typed text is then assigned to a variable.
- <variable> = input(<prompt>)
- >>> name = input("Enter your name: ")
- Enter your name: Mohammad
- >>> name
- 'Mohammad'
- What does input() always return, no matter what the user types?
- PYTHON BASICS  •  LECTURE 1 (REVISED)
- 11

### Slide 12

- A GOTCHA WORTH KNOWING
- input() Always Returns a String
- >>> number = input("Enter a number: ")
- Enter a number: 3
- >>> number
- '3'
- ⚠  Still a string — even though it looks like a number!
- ?
- Discuss with a neighbor
- If number is really '3' (a string), what happens when you try number + 1?
- Why might Python play it safe and always return a string?
- PYTHON BASICS  •  LECTURE 1 (REVISED)
- 12

### Slide 13

- CONCEPT 4 OF 5
- Converting Input to Numbers
- The modern, recommended way: wrap input() in int() or float() to convert the text directly to a number.
- >>> number = int(input("Enter: "))
- Enter: 3
- >>> number
- 3
- # an int, no quotes!
- >>> number = float(input("Enter: "))
- Enter: 3.7
- >>> number
- 3.7
- # a float, no quotes!
- ⚠
- Modern-standards note: avoid eval(input(...))
- Older courses taught eval(input(...)) to convert text to numbers. It still works, but eval() runs whatever text the user types as real Python code — a serious security risk outside a classroom. Prefer int()/float(), or the safer ast.literal_eval() when you truly need to evaluate an expression.
- PYTHON BASICS  •  LECTURE 1 (REVISED)
- 13

### Slide 14

- REFERENCE
- Explicit Datatype Conversion
- Use int, float, and str to convert values between types on demand.
- >>> x = 10
- >>> float(x)
- 10.0
- >>> str(x)
- '10'
- >>> y = "20"
- >>> float(y)
- 20.0
- >>> int(y)
- 20
- int → str
- str(10)  →  '10'
- int → float
- float(10)  →  10.0
- float → int
- int(30.0)  →  30
- str → int
- int('20')  →  20
- str → float
- float('20')  →  20.0
- PYTHON BASICS  •  LECTURE 1 (REVISED)
- 14

### Slide 15

- TRY IT
- 5-MINUTE BUILD
- Exercise: Tiny Number Doubler
- Write a program that asks the user for a number and prints double its value — as a number, not text.
- Requirements
- Prompt: "Enter a number: "
- Convert the input to a float
- Multiply it by 2
- Print the result with a friendly message using an f-string (next slide!)
- Bonus: handle both whole numbers and decimals correctly
- # starter.py
- value = ____________
- doubled = ____________
- print(______________)
- # Sample run:
- # Enter a number: 4.5
- # Double of 4.5 is 9.0
- PYTHON BASICS  •  LECTURE 1 (REVISED)
- 15

### Slide 16

- CONCEPT 5 OF 5
- Simultaneous Assignment & Swapping
- Python can assign multiple values to multiple variables in a single statement.
- This is especially handy for swapping the values of two variables.
- >>> x, y = 2, 3
- >>> x
- 2
- >>> y
- 3
- The old way (3 steps, needs a temp variable):
- >>> temp = x
- >>> x = y
- >>> y = temp
- The Pythonic way (1 line, no temp needed):
- >>> x, y = y, x
- PYTHON BASICS  •  LECTURE 1 (REVISED)
- 16

### Slide 17

- NAMING THINGS
- Identifiers: The Rules
- Thus far we've used different names for variables — these names are technically called identifiers.
- Must begin with a letter or underscore
- May be followed by any sequence of letters, digits, or underscores
- Cannot start with a digit
- Modern style (PEP 8): use snake_case for variables — e.g. student_name, total_score
- >>> x1 = 10
- >>> y_effect = 1.5
- >>> celsius = 32
- >>> 2celsius = 32
- File "<stdin>", line 1
- 2celsius = 32
- SyntaxError: invalid syntax
- PYTHON BASICS  •  LECTURE 1 (REVISED)
- 17

### Slide 18

- NAMING THINGS, CONTINUED
- Case-Sensitive & Reserved Words
- >>> x = 10
- >>> X = 5.7
- >>> print(x, X)
- 10 5.7
- x and X are different identifiers — Python is case-sensitive throughout.
- Some words belong to Python itself (keywords) and can never be used as identifiers:
- False
- class
- finally
- is
- return
- None
- continue
- for
- lambda
- try
- True
- def
- from
- nonlocal
- while
- and
- del
- global
- not
- with
- as
- elif
- if
- or
- yield
- async
- await
- in
- raise
- pass
- PYTHON BASICS  •  LECTURE 1 (REVISED)
- 18

### Slide 19

- QUICK CHECK
- VALID OR INVALID?
- Spot the Legal Identifier
- total_2
- ✓
- Valid
- 2total
- ✗
- Invalid
- _hidden
- ✓
- Valid
- class
- ✗
- Invalid
- my-value
- ✗
- Invalid
- myValue
- ✓
- Valid
- PYTHON BASICS  •  LECTURE 1 (REVISED)
- 19

### Slide 20

- PRODUCING NEW VALUES
- Expressions
- An expression combines literals, variables, and operators to produce a new value.
- The + operator adds numbers together.
- The * operator multiplies numbers together.
- Applied to strings, + concatenates (glues) them instead.
- >>> x = 2 + 3
- >>> print(x)
- 5
- >>> print(5 * 7)
- 35
- >>> print("5" + "7")
- '57'
- Same operator (+), very different behavior — addition vs. concatenation.
- PYTHON BASICS  •  LECTURE 1 (REVISED)
- 20

### Slide 21

- REFERENCE
- Python's Built-In Numeric Operators
- +
- Addition
- -
- Subtraction
- *
- Multiplication
- /
- Float (true) division
- **
- Exponentiation
- //
- Integer (floor) division
- %
- Remainder (modulo)
- abs()
- Absolute value
- >>> x, y = 6, 2
- >>> print(x - y, x / y, x // y, x * y, x ** y, x % y, abs(-x))
- 4 3.0 3 12 36 0 6
- PYTHON BASICS  •  LECTURE 1 (REVISED)
- 21

### Slide 22

- NEW SINCE 2018
- MODERN PYTHON (3.6+)
- f-strings: The Modern Way to Format Text
- Older code glues strings together with + — it gets messy fast, especially mixing types.
- An f-string (formatted string literal) lets you embed expressions directly inside { } braces.
- This is now the standard, recommended way to build readable output in Python.
- Before (string concatenation):
- name = "Mo"; age = 21
- print(name + " is " + str(age))
- After (f-string):
- name = "Mo"; age = 21
- print(f"{name} is {age}")
- Mo is 21
- # no str() conversion needed!
- PYTHON BASICS  •  LECTURE 1 (REVISED)
- 22

### Slide 23

- TWO WAYS TO CONVERT TYPES
- Implicit Type Conversion
- Implicit conversion happens automatically, only between numeric values.
- int + float → float (Python promotes the int so no precision is lost).
- str + int (or float) → TypeError, since text isn't numeric.
- Same-type operands never trigger a conversion.
- >>> print(2 + 3.4)
- 5.4
- >>> print(9 / 5 * 27 + 32)
- 80.6
- >>> print(9 // 5 * 27 + 32)
- 59
- >>> print("3" + 4)
- TypeError: can only concatenate str
- (not "int") to str
- PYTHON BASICS  •  LECTURE 1 (REVISED)
- 23

### Slide 24

- TRY IT
- PAIRED EXERCISE · 8 MINUTES
- Exercise: Celsius → Fahrenheit Converter
- Formula: F = C × 9/5 + 32. Work with a partner — one types, one reads instructions aloud.
- Steps
- Ask the user for a Celsius temperature (as a float)
- Compute Fahrenheit using the formula above
- Print the result using an f-string, rounded to 1 decimal
- Stretch goal: also print whether it's freezing (F < 32)
- celsius = float(input("C: "))
- fahrenheit = ____________
- print(f"____________")
- # Sample run:
- # C: 100
- # 100.0C is 212.0F
- PYTHON BASICS  •  LECTURE 1 (REVISED)
- 24

### Slide 25

- FROM THE SHELL TO REAL PROGRAMS
- Saving Code: Modules
- Typing code interactively is great for experiments, but everything is lost when you close the shell.
- To reuse code, we save definitions into a file called a module (or script) instead.
- A Python module is simply a plain-text file ending in .py — created with any code editor.
- Run it from a terminal with:  python filename.py
- # hello.py
- print("Hello, world!")
- $ python hello.py
- Hello, world!
- PYTHON BASICS  •  LECTURE 1 (REVISED)
- 25

### Slide 26

- UPDATED
- TOOLING, REFRESHED FOR TODAY
- Where to Actually Write Python
- IDLE still ships with Python, but most learners today reach for a friendlier editor.
- VS Code
- Free, industry-standard editor with a Python extension: autocomplete, debugging, and a built-in terminal.
- Recommended for this course
- Google Colab / Jupyter
- Runs in the browser, nothing to install — great for quick experiments and mixing notes with code.
- Zero setup
- Replit / Trinket
- In-browser editor and runner — perfect for the quick 60-second exercises we do together in class.
- Great for live coding
- IDLE
- Ships with every Python install. Still fine for short scripts, but fewer features than the options above.
- The 2018 default
- PYTHON BASICS  •  LECTURE 1 (REVISED)
- 26

### Slide 27

- CHALLENGE
- PUTTING IT ALL TOGETHER
- 10-Minute Pair Challenge: Mini Receipt
- Write a program that reads an item name and a price, then prints a friendly one-line receipt.
- Must use:
- input() to collect the item name and price
- float() to convert the price
- An identifier of your own choosing (snake_case!)
- An f-string to print the final receipt line
- At least one arithmetic operator (e.g. add 8% tax)
- item = input("Item: ")
- price = float(input("Price: "))
- total = price * 1.08
- print(f"{item}: ${total:.2f}")
- # Sample run:
- # Item: Coffee
- # Price: 4.50
- Coffee: $4.86
- PYTHON BASICS  •  LECTURE 1 (REVISED)
- 27

### Slide 28

- RECAP 1 OF 2
- Summary: Building Blocks
- 1
- Identifiers
- Names for variables, functions, etc.
- Start with a letter/underscore
- Case-sensitive
- 2
- Expressions
- Fragments that produce data
- Built from literals, variables, operators
- Follow standard precedence rules
- 3
- Statements
- Programs are built from statements
- Assignment uses =
- One statement per line, typically
- PYTHON BASICS  •  LECTURE 1 (REVISED)
- 28

### Slide 29

- RECAP 2 OF 2
- Summary: Values & Conversion
- 1
- Literals & Variables
- A literal represents a fixed value
- A variable is a named reference to a value
- Assignment: variable = value
- 2
- Operators
- Combine expressions: + - * / // % **
- + also concatenates strings
- abs() returns absolute value
- 3
- Type Conversion
- Explicit: int(), float(), str()
- Implicit: automatic for numeric mixes only
- Prefer int()/float() over eval()
- PYTHON BASICS  •  LECTURE 1 (REVISED)
- 29

### Slide 30

- EXIT TICKET
- BEFORE YOU GO
- On a sticky note (or the LMS): write one line of code you wrote today, and one thing that's still fuzzy.
- We covered today
- Literals, variables, and assignment
- How variables really reference values
- input(), and converting text to numbers
- Identifiers and Python's naming rules
- Expressions, operators, and f-strings
- Next Lecture
- Functions — Part I
- We'll take everything from today — expressions, variables, conversion — and wrap it into reusable functions.
- PYTHON BASICS  •  LECTURE 1 (REVISED)
- 30