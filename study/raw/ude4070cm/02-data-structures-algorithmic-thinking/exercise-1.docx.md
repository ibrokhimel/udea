---
source_file: "UDE4070CM Fundamentals of Business Programming/02 Data Structures & Algorithmic Thinking/exercise-1.docx"
module: "UDE4070CM Fundamentals of Business Programming"
week: "02 Data Structures & Algorithmic Thinking"
type: docx
info: "0 images"
sha256: 3ec6a19a0871484ad285acf4ccf2dec4989a96dcf1a0b1efca6069d9972e5603
---

# exercise-1.docx

Exercise – Electricity Bill Calculator

Practice functions, conditional statements, input, and return values.

Write a Python program to calculate an electricity bill based on the number of units consumed.

Your program must use a function called:

def eb_bill(units):

Electricity Tariff

| Units Used | Rate |
|---|---|
| First 100 units | ₹2 per unit |
| 101–200 units | ₹3 per unit |
| Above 200 units | ₹5 per unit |

Requirements

Your program should:

Ask the user to enter the number of units used last month.

Create a function named eb_bill(units).

Use if, elif, and else inside the function.

Calculate the electricity bill according to the tariff.

Return the calculated bill from the function.

Display the final bill.

Example

If the user enters:

Enter the units used last month: 250

The calculation should be:

First 100 units  → 100 × ₹2 = ₹200

Next 100 units   → 100 × ₹3 = ₹300

Remaining 50     → 50 × ₹5 = ₹250

Therefore:

Total Bill = ₹750

Expected Output

Enter the units used last month: 250

EB bill is: ₹750

Part A – Algorithm

Write an algorithm for your program.

Step 1: Start

Step 2: ______________________________

Step 3: ______________________________

Step 4: ______________________________

Step 5: ______________________________

Step 6: ______________________________

Step 7: ______________________________

Step 8: Stop

Part B – Flowchart

Draw a flowchart for your program.

Your flowchart should include:

Start

Input units

Call the function

Decision for unit range

Bill calculation

Return bill

Display bill

End

Use the correct flowchart symbols.

Part C – Python Program

Write the Python program using a function:

def eb_bill(units):

# Write your code here

Then ask the user to enter the units and display the bill.

Part D – Test Your Program

Test your program with the following inputs:

| Units | Expected Bill |
|---|---|
| 50 | ₹100 |
| 100 | ₹200 |
| 150 | ₹350 |
| 200 | ₹500 |
| 250 | ₹750 |
| 350 | ₹1250 |

Challenge

Modify your program so that if the user enters 0 or a negative number, it displays:

Invalid units!

Example:

Enter the units used last month: -20

Invalid units!

Submission

Your submission should contain:

Problem Statement

Algorithm

Flowchart

Python Program

Sample Output

Challenge Solution