---
source_file: "UDE4070CM Fundamentals of Business Programming/04 Error Handling & Robust Programming/k_exercise-4.docx"
module: "UDE4070CM Fundamentals of Business Programming"
week: "04 Error Handling & Robust Programming"
type: docx
info: "0 images"
sha256: c91a131e4f490ae0350c61816c4bc99ddf88919446930260a33d8dbe1791f391
---

# k_exercise-4.docx

Exercise: Student ID Search System

Develop a simple Student ID Search System using the Binary Search Algorithm.

Problem

A university stores student ID numbers in sorted order:

1021

1045

1078

1102

1135

1170

1204

1248

1280

1325

Create a Python program that allows a staff member to enter a Student ID and searches for it using Binary Search.

The program should repeatedly divide the search area into smaller parts until the Student ID is found or there are no more items to search.

Task 1 — Plain English Algorithm

Write the algorithm in simple English.

Your algorithm should explain:

How the sorted Student ID list is stored

How the search range is identified

How the middle element is calculated

What happens when the middle value equals the Student ID

What happens when the Student ID is smaller than the middle value

What happens when the Student ID is larger than the middle value

What happens if the Student ID does not exist

Task 2 — Pseudocode

Write the pseudocode for your Binary Search solution.

Use appropriate keywords such as:

START

SET

INPUT

WHILE

IF

ELSE IF

ELSE

OUTPUT

STOP

Task 3 — Python Program

Write the Python program based on your algorithm and pseudocode.

The program should:

Store the Student IDs in a sorted list.

Ask the user to enter a Student ID.

Apply the Binary Search algorithm.

Display the position if the Student ID is found.

Display an appropriate message if the Student ID is not found.

Expected Output

Example 1:

===== STUDENT ID SEARCH =====

Enter Student ID: 1170

Student ID found!

Position: 6

Example 2:

===== STUDENT ID SEARCH =====

Enter Student ID: 1150

Student ID not found!

Challenge

Modify the program to count and display the number of comparisons required to find the Student ID.

Example:

Student ID found!

Position: 6

Comparisons: 3