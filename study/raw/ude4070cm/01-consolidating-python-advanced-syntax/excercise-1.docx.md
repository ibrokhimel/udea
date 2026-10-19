---
source_file: "UDE4070CM Fundamentals of Business Programming/01 Consolidating Python & Advanced Syntax/excercise_1.docx"
module: "UDE4070CM Fundamentals of Business Programming"
week: "01 Consolidating Python & Advanced Syntax"
type: docx
info: "0 images"
sha256: 5851bd8aa2184890c0b10e8bd028ea203a44d4888968c885b1b0f528e02a110a
---

# excercise_1.docx

Task 1: 
Write a Python program that asks the user for their name, age, and course. The program should then display a friendly welcome message using the information entered by the user.

Requirements:

Ask the user to enter their name.

Ask the user to enter their age.

Ask the user to enter their course.

Display the information using f-strings.

Extend the program to calculate the user's approximate year of birth.

Answer

name = input("What is your name? ")

age = int(input("How old are you? "))

course = input("What is your course? ")

print(f"Hello {name}!")

print(f"You are {age} years old.")

print(f"Welcome to {course}!")

birth_year = 2026 - age

print(f"You were probably born in {birth_year}.")