---
source_file: "UDE4070CM Fundamentals of Business Programming/03 Recursion & Algorithmic Problem Solving/exercise-2.docx"
module: "UDE4070CM Fundamentals of Business Programming"
week: "03 Recursion & Algorithmic Problem Solving"
type: docx
info: "0 images"
sha256: 5a2d32cf75fd4a578ce303fbfa9bf6bdcbdda17553591e703acfa523433a626c
---

# exercise-2.docx

Exercise: Smart Cinema Seat Analyzer

You are developing a simple system for a cinema hall.

The cinema has 20 seats. Each seat can be either:

O = Available

X = Booked

The program should analyze the current seat status.

Task

Ask the user to enter the status of each of the 20 seats.

For each seat, the user should enter:

1 → Available

2 → Booked

The program should:

Count the total number of booked seats.

Count the total number of available seats.

Calculate the percentage of seats that are booked.

Display the first available seat number.

Display the last available seat number.

Check whether the cinema is:

Full → all seats booked

Almost Full → 80% or more seats booked

Available → less than 80% booked

Part 1 — Identify the Inputs

1. ______________________________________

2. ______________________________________

Part 2 — Identify the Outputs

1. ______________________________________

2. ______________________________________

3. ______________________________________

4. ______________________________________

5. ______________________________________

Part 3 — Write the Algorithm

Write the solution as step-by-step instructions.

Step 1: ______________________________________

Step 2: ______________________________________

Step 3: ______________________________________

Step 4: ______________________________________

Step 5: ______________________________________

Step 6: ______________________________________

Step 7: ______________________________________

Step 8: ______________________________________

Part 4 — Write the Pseudocode

START

SET booked_seats = 0

SET available_seats = 0

SET first_available = 0

FOR seat = 1 TO 20

INPUT status

IF ______________________________

_____________________________

ELSE

_____________________________

END IF

END FOR

____________________________________

____________________________________

IF _________________________________

DISPLAY "Cinema Full"

ELSE IF _____________________________

DISPLAY "Cinema Almost Full"

ELSE

DISPLAY "Seats Available"

END IF

STOP

Part 5 — Python Program

Convert your algorithm and pseudocode into a working Python program.

Example Input

Seat 1: 1

Seat 2: 2

Seat 3: 2

Seat 4: 1

...

Where:

1 = Available

2 = Booked

Example Output

========== CINEMA REPORT ==========

Booked Seats: 15

Available Seats: 5

Booking Percentage: 75%

First Available Seat: 1

Last Available Seat: 20

Status: Seats Available