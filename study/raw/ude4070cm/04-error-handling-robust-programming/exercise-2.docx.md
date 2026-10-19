---
source_file: "UDE4070CM Fundamentals of Business Programming/04 Error Handling & Robust Programming/exercise-2.docx"
module: "UDE4070CM Fundamentals of Business Programming"
week: "04 Error Handling & Robust Programming"
type: docx
info: "0 images"
sha256: c5af634691149d4ebb6093eb5eaa13a14d184c6ce8917435d1821a58dec9c69c
---

# exercise-2.docx

### Exercise: Mini ATM System

Create a simple Mini ATM System using:

Plain English Algorithm

Pseudocode

Python Program

#### Problem

Create an ATM program that allows a customer to perform basic banking operations.

The customer should be able to:

💰 Check Balance

💵 Deposit Money

💸 Withdraw Money

🚪 Exit the ATM

The starting balance is $1,000.

##### ATM Menu

===== MINI ATM =====

1. Check Balance

2. Deposit Money

3. Withdraw Money

4. Exit

Enter your choice:

##### Requirements

###### Option 1 – Check Balance

Display the current account balance.

Example:

Your current balance is: $1000

###### Option 2 – Deposit Money

Ask the customer how much money they want to deposit.

Add the amount to the current balance.

Example:

Enter deposit amount: 500

Deposit successful!

Your new balance is: $1500

###### Option 3 – Withdraw Money

Ask the customer how much money they want to withdraw.

Before withdrawing, check whether they have enough money.

If there is enough money:

Withdrawal successful!

Your remaining balance is: $700

If there is not enough money:

Insufficient balance!

###### Option 4 – Exit

Display:

Thank you for using the ATM!

Goodbye!

### Task 1: Write the Algorithm

Write the solution in simple English steps.

Your algorithm should explain:

How the ATM menu is displayed

How the user's choice is checked

What happens when they select Check Balance

What happens when they select Deposit

What happens when they select Withdraw

What happens when they select Exit

Example format:

1. Start

2. Set the initial balance to $1000

3. Display the ATM menu

4. ______________________________

5. ______________________________

6. ______________________________

7. ______________________________

8. ______________________________

9. Stop

### Task 2: Write the Pseudocode

Convert your algorithm into pseudocode.

Use appropriate keywords such as:

START

SET

DISPLAY

INPUT

IF

ELSE IF

ELSE

OUTPUT

STOP

Think carefully about what should happen when:

The customer deposits money

The customer withdraws more money than the balance

The customer enters an invalid menu option

### Task 3: Write the Python Program

Now convert your pseudocode into a Python program.

Your program should:

Store the starting balance

Display the ATM menu

Accept the user's choice

Check the balance

Deposit money

Withdraw money

Prevent withdrawal when there is insufficient balance

Exit when the user chooses option 4

Display an appropriate message for an invalid choice

##### Example Output

Welcome to Mini ATM

===== MINI ATM =====

1. Check Balance

2. Deposit Money

3. Withdraw Money

4. Exit

Enter your choice: 2

Enter deposit amount: 500

Deposit successful!

Your new balance is: $1500

Then:

===== MINI ATM =====

1. Check Balance

2. Deposit Money

3. Withdraw Money

4. Exit

Enter your choice: 3

Enter withdrawal amount: 200

Withdrawal successful!

Your remaining balance is: $1300