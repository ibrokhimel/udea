---
source_file: "UDE4070CM Fundamentals of Business Programming/02 Data Structures & Algorithmic Thinking/lecture-2-functions-part-i.pptx"
module: "UDE4070CM Fundamentals of Business Programming"
week: "02 Data Structures & Algorithmic Thinking"
type: pptx
info: "28 slides"
sha256: c3e839e52426a637f1b5781a0d823bd98cb1d71dd716c1be4119d07f0fad5e4c
---

# lecture-2-functions-part-i.pptx



### Slide 1

- PYTHON PROGRAMMING  ·  COURSE MODULE 2
- Functions — Part I
- Defining Functions  ·  Parameters & Arguments  ·  return  ·  Local Scope  ·  Defaults
- >>> def greet(name):
- ...     return f"Hi, {name}!"
- ...
- >>> greet("Nodira")
- 'Hi, Nodira!'
- Continuing from Lecture 1: Basic Elements of Python Programs
- Lecture 2

### Slide 2

- SESSION ROADMAP
- Today's Session
- Last Time
- Literals, variables & assignment
- input() and type conversion
- Identifiers & naming rules
- Expressions, operators, f-strings
- Today's Focus
- Why we write functions
- Defining functions with def
- Parameters vs. arguments
- return vs. print
- Local scope & default values
- How We'll Learn It
- Live code-alongs
- Quick checks & predictions
- Hands-on exercises
- One paired mini-project
- PYTHON BASICS  •  LECTURE 2  •  FUNCTIONS PART I
- 02

### Slide 3

- WARM-UP
- BEFORE WE START
- Why might a programmer bother writing a function
- instead of just repeating code?
- Discuss with a neighbor for 30 seconds, then we'll compare guesses.
- A: It makes the program run faster
- B: It avoids repeating the same code, and makes it reusable & easier to fix
- C: Python requires it for every program
- D: It hides the code from other programmers
- Reveal: B — reusability, readability, and easier maintenance.
- PYTHON BASICS  •  LECTURE 2  •  FUNCTIONS PART I
- 03

### Slide 4

- THE MOTIVATION
- The Problem With Repeating Code
- Imagine printing a formatted greeting for three different people.
- Without functions, we'd copy and paste the same print logic again and again.
- If we ever need to change the greeting format, we'd have to update it everywhere it was copied.
- Functions let us write the logic once and reuse it as many times as we like.
- # Without a function — repetitive
- print("Hello, Aziz! Welcome!")
- print("Hello, Dilnoza! Welcome!")
- print("Hello, Jasur! Welcome!")
- # What if "Welcome!" should become
- # "Welcome aboard!" everywhere?
- PYTHON BASICS  •  LECTURE 2  •  FUNCTIONS PART I
- 04

### Slide 5

- CONCEPT 1 OF 6
- Defining a Function
- A function definition begins with the keyword def, followed by a name, parentheses, and a colon.
- The indented block beneath it is the function's body — the code that runs when the function is called.
- Defining a function does not run it — it just teaches Python the recipe.
- def name(parameters):
- def greet(name):
- print(f"Hello, {name}! Welcome!")
- # Nothing printed yet —
- # we only defined the function
- PYTHON BASICS  •  LECTURE 2  •  FUNCTIONS PART I
- 05

### Slide 6

- CONCEPT 2 OF 6
- Calling a Function
- A function only runs when you call it — write its name followed by parentheses.
- Anything inside the parentheses is passed in as the value(s) the function needs to do its job.
- You can call the same function as many times as you like, with different values each time.
- def greet(name):
- print(f"Hello, {name}! Welcome!")
- >>> greet("Aziz")
- Hello, Aziz! Welcome!
- >>> greet("Dilnoza")
- Hello, Dilnoza! Welcome!
- PYTHON BASICS  •  LECTURE 2  •  FUNCTIONS PART I
- 06

### Slide 7

- TRY IT
- 3-MINUTE EXERCISE
- Write Your First Function
- Open your editor of choice and complete the function below, then call it twice with different values.
- Requirements
- Name the function shout
- It takes one parameter: a word
- It prints that word in uppercase, followed by "!!!"
- Call it with two different words
- def shout(word):
- ____________________
- shout("python")
- shout("functions")
- # Expected output:
- # PYTHON!!!
- # FUNCTIONS!!!
- PYTHON BASICS  •  LECTURE 2  •  FUNCTIONS PART I
- 07

### Slide 8

- CONCEPT 3 OF 6
- Parameters vs. Arguments
- A parameter is the name listed in the function definition — it's a placeholder.
- An argument is the actual value you pass in when you call the function.
- People often use the words interchangeably, but knowing the distinction helps you read error messages.
- def greet(name):
- ↑
- parameter
- print(f"Hi, {name}")
- >>> greet("Nodira")
- ↑
- argument
- PYTHON BASICS  •  LECTURE 2  •  FUNCTIONS PART I
- 08

### Slide 9

- CONCEPT 3 OF 6, CONTINUED
- Functions Can Take Multiple Parameters
- Separate multiple parameters with commas in the function definition.
- Arguments are matched to parameters by position, left to right, unless you name them.
- def introduce(name, age, city):
- print(f"{name} is {age},
- from {city}")
- >>> introduce("Malika", 20, "Tashkent")
- Malika is 20, from Tashkent
- PYTHON BASICS  •  LECTURE 2  •  FUNCTIONS PART I
- 09

### Slide 10

- QUICK CHECK
- 60-SECOND CHECK-IN
- Predict the Output
- def power(base, exponent):
- print(base ** exponent)
- >>> power(2, 5)
- ?
- >>> power(5, 2)
- ?
- Vote with fingers: 1, 2, or 3
- 1 — Both calls print the same number
- 2 — power(2, 5) prints 32, power(5, 2) prints 25
- 3 — This raises an error
- Answer: 2 — argument order matters! base and exponent swap roles.
- PYTHON BASICS  •  LECTURE 2  •  FUNCTIONS PART I
- 10

### Slide 11

- CONCEPT 4 OF 6
- return vs. print: A Crucial Difference
- print() displays a value on the screen — it doesn't give that value back to your code.
- return sends a value back to wherever the function was called, so it can be stored or reused.
- A function with no return statement gives back None by default.
- def add_print(a, b):
- print(a + b)
- def add_return(a, b):
- return a + b
- >>> x = add_print(2, 3)
- 2
- >>> print(x)
- None
- PYTHON BASICS  •  LECTURE 2  •  FUNCTIONS PART I
- 11

### Slide 12

- CONCEPT 4 OF 6, CONTINUED
- Using return Correctly
- Because add_return actually returns a value, we can store it in a variable and use it later.
- This is what makes functions composable — you can feed the output of one into another calculation.
- >>> x = add_return(2, 3)
- >>> print(x)
- 5
- >>> y = add_return(x, 10)
- >>> print(y)
- 15
- Rule of thumb: use return when a function computes a value you'll need again. Use print() only for the final on-screen display.
- PYTHON BASICS  •  LECTURE 2  •  FUNCTIONS PART I
- 12

### Slide 13

- TRY IT
- 5-MINUTE EXERCISE
- Exercise: A Function That Returns
- Write a function that computes something and hands the result back with return — not print.
- Requirements
- Name it rectangle_area
- Parameters: width, height
- Return the product (don't print it inside the function)
- Call it and print the result yourself, outside the function
- def rectangle_area(width, height):
- ____________________
- result = rectangle_area(4, 5)
- print(result)
- # Expected output:
- # 20
- PYTHON BASICS  •  LECTURE 2  •  FUNCTIONS PART I
- 13

### Slide 14

- CONCEPT 5 OF 6
- Local Scope
- Variables created inside a function — including its parameters — only exist while that function runs.
- This is called the variable's local scope.
- Once the function finishes, those local variables disappear; you can't access them from outside.
- def square(n):
- result = n * n
- return result
- >>> square(4)
- 16
- >>> print(result)
- NameError: name 'result' is not defined
- PYTHON BASICS  •  LECTURE 2  •  FUNCTIONS PART I
- 14

### Slide 15

- VISUALIZING SCOPE
- Two Separate Worlds: Global vs. Local
- Each function call gets its own private workspace for its local variables — separate from the global (main program) scope.
- Global scope (main program)
- n = 4
- answer = square(n)
- n and answer live here, for as long as the program runs.
- Local scope (inside square())
- n = 4
- result = n * n
- # result = 16
- This n and result vanish the moment square() returns.
- PYTHON BASICS  •  LECTURE 2  •  FUNCTIONS PART I
- 15

### Slide 16

- QUICK CHECK
- SPOT THE ERROR
- Will This Code Work?
- def set_score():
- score = 100
- set_score()
- print(score)
- Vote: works, or error?
- 1 — Prints 100
- 2 — Raises NameError
- Answer: 2 — score is local to set_score() and never escapes it. The global program never sees it.
- PYTHON BASICS  •  LECTURE 2  •  FUNCTIONS PART I
- 16

### Slide 17

- CONCEPT 6 OF 6
- Default Parameter Values
- You can give a parameter a default value in the function definition.
- If the caller doesn't supply that argument, Python uses the default instead.
- This makes some parameters optional, which is great for common cases.
- def greet(name, greeting="Hello"):
- print(f"{greeting}, {name}!")
- >>> greet("Aziz")
- Hello, Aziz!
- >>> greet("Aziz", "Salom")
- Salom, Aziz!
- PYTHON BASICS  •  LECTURE 2  •  FUNCTIONS PART I
- 17

### Slide 18

- A FLEXIBLE CALLING STYLE
- Keyword Arguments
- Instead of relying on position, you can name arguments when calling a function.
- Keyword arguments can be passed in any order, and make the call self-documenting.
- You can mix positional and keyword arguments, but positional ones must come first.
- def introduce(name, age, city):
- print(f"{name}, {age}, {city}")
- >>> introduce(city="Samarkand",
- ...            name="Otabek",
- ...            age=19)
- Otabek, 19, Samarkand
- PYTHON BASICS  •  LECTURE 2  •  FUNCTIONS PART I
- 18

### Slide 19

- TRY IT
- 5-MINUTE EXERCISE
- Exercise: Order With a Default Tip
- Combine parameters, a default value, and return in one function.
- Requirements
- Name it total_with_tip
- Parameters: bill, tip_percent=10
- Return bill plus the tip amount
- Call it once with just a bill, and once overriding the tip
- def total_with_tip(bill, tip_percent=10):
- ____________________
- print(total_with_tip(50))
- print(total_with_tip(50, 20))
- # Expected output:
- # 55.0
- # 60.0
- PYTHON BASICS  •  LECTURE 2  •  FUNCTIONS PART I
- 19

### Slide 20

- GOOD PRACTICE
- DOCUMENTING YOUR FUNCTIONS
- Docstrings: Explaining What a Function Does
- A docstring is a short description written as the first line inside a function, using triple quotes.
- It explains what the function does, its parameters, and what it returns.
- Typing help(function_name) shows the docstring — future you (and your teammates) will thank you.
- def rectangle_area(width, height):
- """Return the area of a
- rectangle given its width
- and height."""
- return width * height
- >>> help(rectangle_area)
- Return the area of a rectangle
- given its width and height.
- PYTHON BASICS  •  LECTURE 2  •  FUNCTIONS PART I
- 20

### Slide 21

- PUTTING FUNCTIONS TOGETHER
- Functions Calling Functions
- A function's body can call other functions — including ones you wrote yourself.
- This lets you build small, focused functions and combine them into bigger behavior.
- This idea is called decomposition: breaking a big problem into small, reusable pieces.
- def square(n):
- return n * n
- def sum_of_squares(a, b):
- return square(a) + square(b)
- >>> sum_of_squares(3, 4)
- 25
- PYTHON BASICS  •  LECTURE 2  •  FUNCTIONS PART I
- 21

### Slide 22

- A HANDY TRICK
- Returning More Than One Value
- A function can return multiple values at once, separated by commas.
- Python packages them into a tuple, which you can unpack into separate variables — just like simultaneous assignment from Lecture 1!
- def min_max(numbers):
- return min(numbers), max(numbers)
- >>> lowest, highest = min_max(
- ...     [4, 9, 1, 7])
- >>> lowest
- 1
- >>> highest
- 9
- PYTHON BASICS  •  LECTURE 2  •  FUNCTIONS PART I
- 22

### Slide 23

- TRY IT
- 6-MINUTE EXERCISE
- Exercise: Two Functions, One Answer
- Practice decomposition: write a small helper function, then call it from a second function.
- Requirements
- Write is_even(n) — returns True if n is divisible by 2
- Write count_evens(numbers) — loops isn't required yet; just call is_even on 3 fixed numbers and count Trues
- Bonus: add a docstring to each function
- def is_even(n):
- ____________________
- def count_evens(a, b, c):
- ____________________
- print(count_evens(2, 3, 4))
- # Expected output: 2
- PYTHON BASICS  •  LECTURE 2  •  FUNCTIONS PART I
- 23

### Slide 24

- DEBUGGING TIPS
- Common Function Pitfalls
- !
- Forgetting return
- The function computes a value but never returns it — the caller gets None instead.
- !
- Confusing print & return
- print() only displays; it doesn't hand a value back for reuse in your code.
- !
- Using a local variable outside
- Variables created inside a function disappear once it finishes running.
- !
- Wrong argument order
- Positional arguments are matched left to right — order matters unless you use keywords.
- PYTHON BASICS  •  LECTURE 2  •  FUNCTIONS PART I
- 24

### Slide 25

- CHALLENGE
- PUTTING IT ALL TOGETHER
- 10-Minute Pair Challenge: Grade Calculator
- Write a function that turns a numeric score into a letter grade, and reuse it for a whole class list.
- Must use:
- def letter_grade(score) with a default of 100 for max
- return (not print) inside the function
- A docstring describing what it does
- At least 3 calls with different scores, printed outside the function
- Bonus: a second function that calls letter_grade for a list of scores
- def letter_grade(score):
- """Convert a score to a
- letter grade."""
- if score >= 90:
- return "A"
- return "B or below"
- # (if/else arrives next lecture —
- #  a sneak peek for now!)
- PYTHON BASICS  •  LECTURE 2  •  FUNCTIONS PART I
- 25

### Slide 26

- RECAP 1 OF 2
- Summary: Defining & Calling
- 1
- Defining
- def name(parameters):
- Indented body = the recipe
- Defining ≠ running
- 2
- Calling
- name(arguments) runs it
- Arguments fill in parameters
- Can call many times, many ways
- 3
- Parameters
- Positional: matched by order
- Keyword: matched by name
- Defaults make args optional
- PYTHON BASICS  •  LECTURE 2  •  FUNCTIONS PART I
- 26

### Slide 27

- RECAP 2 OF 2
- Summary: Values & Scope
- 1
- return vs. print
- return hands a value back
- print() only displays it
- No return → function gives None
- 2
- Scope
- Local variables live inside the function only
- They disappear once it returns
- Global and local are separate worlds
- 3
- Composition
- Functions can call other functions
- Break big problems into small ones
- Can return multiple values as a tuple
- PYTHON BASICS  •  LECTURE 2  •  FUNCTIONS PART I
- 27

### Slide 28

- EXIT TICKET
- BEFORE YOU GO
- Write one function you wrote today, and one question you still have about return or scope.
- We covered today
- Defining and calling functions
- Parameters, arguments & keyword args
- return vs. print, and None
- Local scope
- Default values, docstrings, composition
- Next Lecture
- Conditionals & Control Flow
- We'll use if / elif / else to make functions like letter_grade() make real decisions.
- PYTHON BASICS  •  LECTURE 2  •  FUNCTIONS PART I
- 28