---
source_file: "UDE4070CM Fundamentals of Business Programming/01 Consolidating Python & Advanced Syntax/python_fundamentals.pptx"
module: "UDE4070CM Fundamentals of Business Programming"
week: "01 Consolidating Python & Advanced Syntax"
type: pptx
info: "25 slides"
sha256: 02de490e39b690e6d96c508935e424dcf0ac51508822eab3c61b0dac9754e23b
---

# python_fundamentals.pptx



### Slide 1

- 🐍
- PYTHON FUNDAMENTALS
- PEP 8  ·  Variables & Data Types  ·  Scope (LEGB)  ·  Type Casting
- CLASS 2  ·  WRITING CLEAN, CORRECT PYTHON

### Slide 2

- 📐
- What Is PEP 8?
- The official style guide for writing Python code.
- PEP 8 stands for Python Enhancement Proposal 8. It doesn't change how Python works — it provides rules that make code easier to read, understand, and maintain.
- 👀
- Easier to read
- 🧠
- Easier to understand
- 🤝
- Consistent between programmers
- 🛠️
- Easier to maintain
- 🏆
- More professional
- PyCharm and similar editors can automatically flag code that doesn't follow PEP 8 conventions — this becomes a habit, not memorization.
- In simple words:  PEP 8 = a set of guidelines for writing clean, readable, and consistent Python code.
- Python Fundamentals — Class 2
- 2

### Slide 3

- ✍️
- PEP 8 in Practice — Naming & Indentation
- ❌ Variable names
- studentName = "John"
- studentAge = 20
- ✅ Variable names
- student_name = "John"
- student_age = 20
- Python uses snake_case for variables and functions.
- ❌ Indentation
- if age >= 18:
- print("Adult")   # inconsistent
- ✅ Indentation
- if age >= 18:
- print("Adult")   # 4 spaces
- PEP 8 recommends exactly 4 spaces per indent level.
- Python Fundamentals — Class 2
- 3

### Slide 4

- ✍️
- PEP 8 in Practice — Spacing, Length & Comments
- Spaces around operators
- ❌
- total=price*quantity
- ✅
- total = price * quantity
- Function names
- ❌
- def CalculateTotal(p, q):
- return p * q
- ✅
- def calculate_total(p, q):
- return p * q
- Comments
- ❌
- x = x + 1  #add one
- ✅
- x = x + 1  # Add one to counter
- Blank lines between functions
- ❌
- def area(r):
- return 3.14*r**2
- def circumf(r):
- ✅
- def area(r):
- return 3.14*r**2
- def circumf(r):
- Comments should explain why or what, when the code isn't already obvious.
- Python Fundamentals — Class 2
- 4

### Slide 5

- 📋
- PEP 8 Quick Reference
- Rule
- Convention
- Example
- Variables
- snake_case
- student_name
- Functions
- snake_case
- calculate_total()
- Classes
- PascalCase
- StudentRecord
- Indentation
- 4 spaces
- print()
- Operators
- spaces around
- x = a + b
- Long lines
- avoid / break
- Break long statements
- Blank lines
- separate sections
- Between functions/classes
- Imports
- at the top
- import math
- Comments
- clear & readable
- # Calculate total
- One complete example — without vs. with PEP 8
- import math
- def CalculateCircleArea(radius):
- area=math.pi*radius**2
- return area
- print("Area:",CalculateCircleArea(5))
- import math
- def calculate_circle_area(radius):
- return math.pi * radius ** 2
- print("Area:", calculate_circle_area(5))
- Python Fundamentals — Class 2
- 5

### Slide 6

- SECTION 2
- 🏷️
- Variables & Data Types
- The building blocks every Python program starts with.

### Slide 7

- 🏷️
- What Is a Variable?
- A variable is a name used to refer to a value stored in memory — think of it as a label attached to a value.
- name = "Rathi"
- age = 35
- salary = 50000
- name
- "Rathi"
- age
- 35
- salary
- 50000
- Important:  Python variables do not need a data type to be explicitly declared. Unlike Java (int age = 35;), Python simply writes age = 35 — it automatically determines that age is an integer.
- Creating a variable
- name = "John"   # str
- age = 20        # int
- height = 5.8    # float
- is_student = True  # bool
- Dynamic typing:  Python determines each variable's data type automatically, based on the value assigned to it.
- Python Fundamentals — Class 2
- 7

### Slide 8

- 🔍
- Dynamic Typing & the type() Function
- Dynamic typing
- The type of a variable is determined at runtime, and the same variable can later refer to a value of a different type.
- x = 10
- print(x)     # 10
- x = "Hello"
- print(x)     # Hello
- x first refers to an int (10), then later the same name refers to a str ("Hello"). Python allows this.
- Checking the type
- Python provides the type() function to check a variable's data type.
- name = "John"
- height = 5.8
- is_student = True
- print(type(name))
- print(type(height))
- print(type(is_student))
- # <class 'str'>
- # <class 'float'>
- # <class 'bool'>
- Python Fundamentals — Class 2
- 8

### Slide 9

- 📦
- Python's Built-in Data Types
- A data type tells Python what kind of data a value represents and what operations can be performed on it.
- Data Type
- Python Type
- Example
- Integer
- int
- 25
- Floating point
- float
- 25.5
- Complex number
- complex
- 3 + 4j
- String
- str
- "Hello"
- Boolean
- bool
- True
- List
- list
- [10, 20, 30]
- Tuple
- tuple
- (10, 20, 30)
- Set
- set
- {10, 20, 30}
- Dictionary
- dict
- {"name": "John"}
- None
- NoneType
- None
- Python Fundamentals — Class 2
- 9

### Slide 10

- 🔢
- Numbers — int, float & complex
- Integer (int)
- a = 10
- b = 3
- print(a + b)   # 13
- print(a - b)   # 7
- print(a * b)   # 30
- print(a / b)   # 3.333...
- Division / always produces a float, even 10 / 2 → 5.0
- Float (float)
- price = 100.50
- quantity = 3
- total = price * quantity
- print(total)
- # 301.5
- A float represents a number containing a decimal value.
- Complex (complex)
- z = 3 + 4j
- print(z.real)   # 3.0
- print(z.imag)   # 4.0
- Real part + imaginary part — used in engineering, math & scientific computing.
- Python Fundamentals — Class 2
- 10

### Slide 11

- 🔤
- Strings & Indexing
- A string is a sequence of characters, written with single or double quotes.
- first_name = "John"
- last_name = "Smith"
- full_name = first_name + " " + last_name
- print(full_name)
- # John Smith
- Each character has a position (index). Python also supports negative indexing from the end.
- P
- 0
- -6
- y
- 1
- -5
- t
- 2
- -4
- h
- 3
- -3
- o
- 4
- -2
- n
- 5
- -1
- name = "Python"
- print(name[0])    # P
- print(name[5])    # n
- print(name[-1])   # n
- Python Fundamentals — Class 2
- 11

### Slide 12

- 🧱
- Boolean, Lists & Tuples
- Boolean (bool)
- is_student = True
- age = 20
- print(age >= 18)
- # True
- # Used heavily in decisions
- List — ordered, mutable
- marks = [80, 75, 90]
- marks[1] = 85
- print(marks)
- # [80, 85, 90]
- Tuple — ordered, immutable
- coords = (10, 20)
- print(coords[0])
- # 10
- coords[0] = 50  # Error!
- List
- Tuple
- Brackets
- [ ]
- ( )
- Mutability
- Mutable
- Immutable
- Can be changed?
- Yes
- No
- Best for
- Changeable collections
- Fixed collections
- Python Fundamentals — Class 2
- 12

### Slide 13

- 🗂️
- Sets & Dictionaries
- Set — unique, unordered values
- numbers = {10, 20, 30, 20, 10}
- print(numbers)
- # {10, 20, 30}
- # duplicates are removed automatically
- Useful whenever you need to work with unique items only.
- Dictionary — key-value pairs
- student = {
- "name": "John",
- "age": 20,
- "mark": 85
- }
- print(student["name"])  # John
- Extremely useful for representing real-world objects & structured data.
- Python Fundamentals — Class 2
- 13

### Slide 14

- ⚖️
- None & Mutable vs. Immutable
- None — absence of a value
- result = None
- print(type(result))
- # <class 'NoneType'>
- student_result = None
- student_result = 85  # set later
- MUTABLE
- Can be changed after creation:
- • list
- • set
- • dictionary
- numbers = [10, 20]
- numbers[0] = 100
- print(numbers)
- # [100, 20]
- IMMUTABLE
- Cannot be changed after creation:
- • int, float, bool
- • str
- • tuple
- name = "Python"
- # cannot change one
- # character directly
- Python Fundamentals — Class 2
- 14

### Slide 15

- 🔄
- Type Conversion & input()
- Basic type conversion (casting)
- age = "25"
- age = int(age)
- print(type(age))  # <class 'int'>
- x = 10
- y = float(x)   # 10.0
- age_text = str(25)  # '25'
- ⚠️  input() ALWAYS returns a string
- age = input("Enter age: ")
- print(type(age))
- # even if user types 25,
- # this prints <class 'str'>
- # To get an integer:
- age = int(input("Enter age: "))
- Why this matters — string concatenation vs. addition
- num1 = input(...)  # '10'
- num2 = input(...)  # '20'
- print(num1 + num2)
- # 1020  (string concatenation!)
- num1 = int(input(...))
- num2 = int(input(...))
- print(num1 + num2)
- # 30  (correct addition)
- Python Fundamentals — Class 2
- 15

### Slide 16

- 🔠
- Naming Rules, Case-Sensitivity & Constants
- Variable naming rules
- •  Can contain letters, numbers, underscores
- •  Cannot start with a number
- •  Cannot contain spaces
- •  Is case-sensitive
- •  Should not use Python keywords
- student_name = "John"   # valid
- student1 = 20            # valid
- student-name = "x"   # invalid
- 1student = 5          # invalid
- Case-sensitivity & constants
- name = "John"
- Name = "David"
- NAME = "Peter"
- # three different variables!
- Constants — Python has no strict constant keyword, but UPPERCASE names signal a value shouldn't change (convention only).
- PI = 3.14159
- MAX_STUDENTS = 50
- UNIVERSITY_NAME = "UDEA"
- Python Fundamentals — Class 2
- 16

### Slide 17

- SECTION 3
- 🔍
- The LEGB Rule
- How Python decides where to look for a variable name.

### Slide 18

- 🔍
- The LEGB Rule
- When Python sees a name, it asks "where is this defined?" — and searches in a fixed order.
- L
- Local
- Inside the current function
- E
- Enclosing
- Outer / nested function
- G
- Global
- Outside all functions
- B
- Built-in
- Python's built-in namespace
- It stops as soon as it finds the name.  Easy memory trick: LEGB = Look Everywhere Going Backwards.
- Important:  LEGB is not about data types. It's about scope — where a name can be accessed — which is a completely separate concept from what kind of value it holds.
- Python Fundamentals — Class 2
- 18

### Slide 19

- 📍
- L — Local & E — Enclosing Scope
- Local — created inside a function
- def student_details():
- name = "Ravi"
- print(name)
- student_details()
- # name only exists INSIDE the function
- Calling print(name) outside the function raises an error — name isn't available there.
- Enclosing — outer function of a nested one
- def outer():
- name = "Ravi"
- def inner():
- print(name)
- inner()
- outer()   # prints: Ravi
- inner() doesn't define name locally, so Python looks one level out — into outer() — and finds it there.
- Python Fundamentals — Class 2
- 19

### Slide 20

- 🌍
- G — Global & B — Built-in Scope
- Global — defined outside all functions
- university = "UDEA"
- def display_university():
- print(university)
- display_university()  # UDEA
- Built-in — Python's own namespace
- numbers = [10, 20, 30]
- print(len(numbers))
- # len() is found in the
- # built-in namespace
- global keyword — modify a global variable from inside a function
- count = 10
- def change_count():
- global count
- count = 20
- change_count()
- print(count)   # 20
- nonlocal keyword — modify an enclosing variable from a nested function
- def outer():
- count = 10
- def inner():
- nonlocal count
- count = 20
- inner()
- print(count)   # 20
- Python Fundamentals — Class 2
- 20

### Slide 21

- 🧭
- Complete LEGB Walkthrough
- Python stops at the first place it finds the name — it never keeps searching after that.
- x = "Global"          # G
- def outer():
- x = "Enclosing"    # E
- def inner():
- x = "Local"     # L
- print(x)
- inner()
- outer()
- # Output: Local
- # (L found first — search stops)
- If Local is removed
- Local ❌ → Enclosing ✅
- Output: Enclosing
- If Enclosing is also removed
- Local ❌ → Enclosing ❌ → Global ✅
- Output: Global
- If Global is also removed (e.g. len())
- Local ❌ → Enclosing ❌ → Global ❌ → Built-in ✅
- Output: uses Python's built-in
- Letter
- Meaning
- Where?
- L
- Local
- Inside the current function
- E
- Enclosing
- Outer / nested function
- G
- Global
- Outside all functions
- B
- Built-in
- Python's built-in namespace
- Python Fundamentals — Class 2
- 21

### Slide 22

- SECTION 4
- 🔁
- Type Casting & Type Checking
- Finding out a value's type — and converting it to another.

### Slide 23

- 🔎
- Type Checking — type() vs. isinstance()
- type()
- age = 25
- print(type(age))
- # <class 'int'>
- isinstance()
- age = 25
- print(isinstance(age, int))
- # True
- print(isinstance(age, str))
- # False
- type()
- isinstance()
- Purpose
- Tells you the exact type
- Checks if value is an instance of a type
- Returns
- The type object
- True or False
- Example
- type(age) → <class 'int'>
- isinstance(age, int) → True
- For beginners, type() is usually the easiest way to see a type.
- Python Fundamentals — Class 2
- 23

### Slide 24

- 🔁
- Type Casting Functions
- Type casting means converting a value from one data type to another.
- int()
- → Integer
- float()
- → Float
- str()
- → String
- bool()
- → Boolean
- list()
- → List
- tuple()
- → Tuple
- set()
- → Set
- age = "25"
- age = int(age)
- print(age)         # 25
- print(type(age))
- # <class 'int'>
- price = 99.99
- price = int(price)
- print(price)   # 99
- # int() truncates,
- # it does NOT round
- x = 1
- print(bool(x))     # True
- print(bool(""))    # False
- print(bool("Hi"))  # True
- print(bool(0))     # False
- Invalid casting:  int("twenty") raises a ValueError — Python can't convert that text to a number. int("20") works fine, because "20" represents a valid integer.
- Python Fundamentals — Class 2
- 24

### Slide 25

- ✅
- Recap — What We Covered
- PEP 8 — the style guide for clean, consistent Python code
- Variables & dynamic typing, and Python's core built-in data types
- Mutable vs. immutable types, and why the distinction matters
- The LEGB rule: Local → Enclosing → Global → Built-in
- global and nonlocal for modifying variables across scopes
- Type checking (type, isinstance) and type casting between types
- Next class: conditions, loops & functions.