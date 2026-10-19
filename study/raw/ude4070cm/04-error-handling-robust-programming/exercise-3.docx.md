---
source_file: "UDE4070CM Fundamentals of Business Programming/04 Error Handling & Robust Programming/exercise-3.docx"
module: "UDE4070CM Fundamentals of Business Programming"
week: "04 Error Handling & Robust Programming"
type: docx
info: "0 images"
sha256: 6d02e41e413a16b92011d5d43ae45017b49d026b7021b28cf3aa325c0d04373b
---

# exercise-3.docx

Exercise: Parcel Tracking System

Develop a simple Parcel Tracking System using the Linear Search Algorithm.

Problem

A delivery company stores parcel tracking numbers in a list.

PK101

PK205

PK310

PK415

PK520

PK625

PK730

Create a Python program that allows a customer to enter their tracking number and searches for it using Linear Search.

The program must check the tracking numbers one by one from the beginning of the list.

Task 1 — Plain English Algorithm

Write the algorithm in simple English.

Your algorithm should explain:

How the tracking numbers are stored

How the customer enters a tracking number

How the search starts

How each tracking number is compared

What happens when the tracking number is found

What happens when the tracking number is not found

Task 2 — Pseudocode

Write the pseudocode for your Linear Search solution.

Use appropriate keywords such as:

START

SET

INPUT

FOR

IF

ELSE

OUTPUT

STOP

Task 3 — Python Program

Write the Python program based on your algorithm and pseudocode.

The program should:

Store the tracking numbers in a list.

Ask the customer to enter a tracking number.

Search the list using Linear Search.

Display the position of the parcel if it is found.

Display an appropriate message if the parcel is not found.

Expected Output

Example 1:

===== PARCEL TRACKING SYSTEM =====

Enter tracking number: PK415

Parcel found!

Position: 4

Example 2:

===== PARCEL TRACKING SYSTEM =====

Enter tracking number: PK999

Parcel not found!

Challenge

Add a delivery status for each parcel.

For example:

PK101 → Order Received

PK205 → In Transit

PK310 → Out for Delivery

PK415 → Delivered

PK520 → In Transit

PK625 → Order Received

PK730 → Delivered

When the customer searches for a tracking number, display both the position and delivery status.