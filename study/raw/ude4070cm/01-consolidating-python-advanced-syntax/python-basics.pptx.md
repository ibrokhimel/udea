---
source_file: "UDE4070CM Fundamentals of Business Programming/01 Consolidating Python & Advanced Syntax/python_basics.pptx"
module: "UDE4070CM Fundamentals of Business Programming"
week: "01 Consolidating Python & Advanced Syntax"
type: pptx
info: "11 slides"
sha256: 6215185141f91a848d6005f8d4fc0020e2345c56aacb4aeacde6759a6c5d0979
---

# python_basics.pptx



### Slide 1

- 🐍
- PYTHON BASICS
- An introduction to programming, Python, and how it powers the software around us
- CLASS 1  ·  GETTING STARTED

### Slide 2

- 💡
- Coding vs. Programming
- Related terms, but not the same thing.
- ⌨️
- Coding
- Writing instructions in a programming language — Python, Java, C++, JavaScript — to translate an idea or solution into working code.
- 🧩
- Programming
- The broader process of creating software: planning, problem-solving, designing, coding, testing, debugging, and maintaining the program.
- Example:  Deciding what features a calculator app needs and how it should work is programming. Writing the Python that performs the calculations is coding.
- Python Basics — Class 1
- 2

### Slide 3

- ⚙️
- How Python Code Runs
- From the code you write to instructions your machine understands.
- Source Code
- print("Hello")
- Compile
- Bytecode
- .pyc
- PVM
- Python Virtual Machine
- Machine Code
- CPU instructions
- COMPILE TIME
- RUNTIME
- HIGH-LEVEL — human readable
- LOW-LEVEL — machine readable
- Key idea:  Python source code is first compiled into bytecode, then the Python Virtual Machine (PVM) interprets that bytecode into machine code the CPU can execute. Compilation happens once; the PVM runs every time your program executes.
- Python Basics — Class 1
- 3

### Slide 4

- 🚀
- Uses of Python
- One language, many types of software development.
- 🤖
- Automation
- Automate repetitive tasks
- ⏰
- Scheduling
- Run tasks at set times
- 📊
- Data Processing
- Read, clean, analyse data
- 🌐
- Web Development
- Build websites & apps
- 🖥️
- Desktop Apps
- GUI-based software
- 📱
- Mobile Development
- Mobile applications
- 🎮
- Game Development
- Games & prototypes
- 🧠
- AI & Machine Learning
- Intelligent systems
- 🗄️
- Database Apps
- Store & manage data
- 🔬
- Scientific Computing
- Math & science calcs
- 🔐
- Cybersecurity
- Security & network tasks
- ☁️
- Cloud & DevOps
- Deployment & infra
- Python Basics — Class 1
- 4

### Slide 5

- 🗂️
- Types of Programming Languages
- A language can belong to more than one category — Python belongs to five.
- 1
- Low-Level
- Machine & Assembly language. Close to hardware, very fast, hard to write.
- 2
- High-Level
- Easier to read & write. Python, Java, C++, C#, JavaScript.
- 3
- Procedural
- Organised into procedures/functions. C, Pascal, Fortran.
- 4
- Object-Oriented
- Objects, classes, inheritance, encapsulation. Java, C++, C#, Python.
- 5
- Functional
- Based on functions & math concepts. Haskell, Lisp, F#.
- 6
- Scripting
- Automation, web dev, system tasks. Python, JavaScript, PHP, Ruby.
- 7
- Declarative
- Describes what to achieve, not how. SQL, HTML, Prolog.
- 🐍 Python is high-level, object-oriented, procedural, functional, and a scripting language — all at once.
- Python Basics — Class 1
- 5

### Slide 6

- 📦
- Python Frameworks & Libraries
- Python = language.  Django/Flask = frameworks.  Pandas/NumPy = libraries & tools.
- 🌐
- Web Development
- Django · Flask · FastAPI
- 📊
- Data Science
- NumPy · Pandas · Matplotlib · SciPy
- 🧠
- AI & Machine Learning
- TensorFlow · PyTorch · Scikit-learn
- 🧪
- Testing
- PyTest · Selenium
- 🖥️
- App Development
- Tkinter · PyQt · Kivy
- 🎮
- Other Applications
- Pygame · Scrapy · Requests
- Python Basics — Class 1
- 6

### Slide 7

- 🔧
- Tools & Languages Built With Python
- 🔹 Cython
- Python + C/C++ capabilities
- 🔹 Coconut
- Functional programming → Python
- 🔹 Hy
- Lisp → Python
- 🔹 Transcrypt
- Python → JavaScript
- 🔹 MyHDL
- Python-based hardware description
- 🔹 RPython
- Used to implement language interpreters
- ⚠️  Careful phrasing:  don't say "Python created these languages." More accurate: Python has been used to implement, compile, or develop several programming languages, compilers, transpilers, and language tools.
- Python Basics — Class 1
- 7

### Slide 8

- 🏢
- Popular Products Using Python
- Instagram
- Backend, extensively
- YouTube
- Several backend services
- Reddit
- Originally built with Python
- Dropbox
- Used extensively
- Pinterest
- Backend infrastructure
- OpenAI
- AI/ML development
- Google
- AI, data & internal tools
- Spotify
- Backend & data processing
- Netflix
- Data science & automation
- Uber
- Data, ML & backend systems
- Quora
- Built extensively with Python
- Disqus
- Python/Django platform
- Python powers real products across Web Development, AI, Data Science, Automation, Cloud & Backend Systems.
- Python Basics — Class 1
- 8

### Slide 9

- 🔓
- What Is Open Source?
- Open Source means software whose source code is publicly available, so people can view, use, modify, and share it according to its license.
- What can developers do with Python open source?
- 📚
- Use existing libraries & frameworks
- 🔍
- View & understand the source code
- ✏️
- Modify code for their needs
- 🚀
- Build applications on open-source packages
- 🐛
- Find & fix bugs
- 🤝
- Contribute code & documentation
- 📦
- Create & share their own packages
- 🌍
- Collaborate with developers worldwide
- Examples: Django · Pandas · NumPy · PyTest · TensorFlow / PyTorch · Requests
- Python Basics — Class 1
- 9

### Slide 10

- 💻
- Installing Python & Setting Up
- Getting your environment ready before we write any code.
- 1
- Download
- Get the latest Python installer from python.org for your OS.
- 2
- Install
- Run the installer — check "Add Python to PATH" during setup.
- 3
- Verify
- Open a terminal and run  python --version  to confirm install.
- 4
- Configure PATH
- Ensure the environment variable points to your Python folder.
- EXAMPLE ENVIRONMENT VARIABLE
- Windows install path:
- C:\Users\Hp\AppData\Local\
- Programs\Python\Python312
- Add this folder (and its Scripts\ subfolder) to your system PATH so "python" and "pip" work from any terminal.
- Python Basics — Class 1
- 10

### Slide 11

- ✅
- Recap — What We Covered
- Coding vs. Programming — and how they relate
- How Python code runs: source → bytecode → PVM → machine code
- The many real-world uses of Python
- Types of programming languages, and where Python fits
- Popular frameworks, libraries & companies using Python
- What open source means, and installing your Python environment
- Next class: writing our first Python program.