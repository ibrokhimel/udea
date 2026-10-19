---
source_file: "UDE4070CM Fundamentals of Business Programming/02 Data Structures & Algorithmic Thinking/exercise-3.docx"
module: "UDE4070CM Fundamentals of Business Programming"
week: "02 Data Structures & Algorithmic Thinking"
type: docx
info: "0 images"
sha256: 1b37ccf874f94277aae1f30cf4550ece7a6380ca3c7861e337988e691a8c8bf7
---

# exercise-3.docx

Exercise - Simple ATM

Create a simple ATM program using Python functions.

The ATM should allow the user to:

1. Check Balance

2. Deposit

3. Withdraw

4. Exit

The program should use separate functions for the ATM operations.

Create the following functions:

def check_balance(balance):

def deposit(balance, amount):

def withdraw(balance, amount):

Initial Balance

The customer's initial account balance is:

₹10,000

Requirements

Your program should:

Set the initial balance to ₹10,000.

Display an ATM menu.

Ask the user to select an option.

Use functions for each operation.

Allow the user to check their balance.

Allow the user to deposit money.

Allow the user to withdraw money.

Prevent withdrawal if the requested amount is greater than the available balance.

Display an appropriate message.

Allow the user to exit the ATM.

Menu

========== ATM ==========

1. Check Balance

2. Deposit

3. Withdraw

4. Exit

Enter your choice:

Part A – Algorithm

Write an algorithm for your program.

Step 1: Start

Step 2: ______________________________

Step 3: ______________________________

Step 4: ______________________________

Step 5: ______________________________

Step 6: ______________________________

Step 7: ______________________________

Step 8: ______________________________

Step 9: Stop

Part B – Flowchart

Draw a flowchart for the ATM program.

Your flowchart should include:

Start

Set initial balance

Display ATM menu

Enter choice

Check choice

Call appropriate function

Display result

Return to menu

Exit

End

Part C – Python Program

Write a Python program using the following functions:

def check_balance(balance):

# Write your code here

def deposit(balance, amount):

# Write your code here

def withdraw(balance, amount):

# Write your code here

Then create the ATM menu and call the appropriate function based on the user's choice.

Part D – Test Your Program

Test your program with the following operations.

Test 1 – Check Balance

Enter your choice: 1

Current Balance: ₹10000

Test 2 – Deposit

Enter your choice: 2

Enter deposit amount: 5000

Amount deposited successfully.

Current Balance: ₹15000

Test 3 – Withdraw

Enter your choice: 3

Enter withdrawal amount: 3000

Please collect your cash.

Current Balance: ₹12000

Test 4 – Insufficient Balance

Enter your choice: 3

Enter withdrawal amount: 20000

Insufficient balance!

Current Balance: ₹12000

Test 5 – Exit

Enter your choice: 4

Thank you for using the ATM!

Challenge 1 – Invalid Amount

Modify the program so that the user cannot deposit or withdraw:

0

Negative amounts

Example:

Enter deposit amount: -500

Invalid amount!

Challenge 2 – PIN Verification

Add a PIN before displaying the ATM menu.

The correct PIN is:

1234

Example:

Enter your PIN: 1234

PIN verified!

========== ATM ==========

1. Check Balance

2. Deposit

3. Withdraw

4. Exit

If the PIN is incorrect:

Enter your PIN: 5678

Incorrect PIN!

Challenge 3 – Withdrawal Limit

Add a daily withdrawal limit of ₹20,000.

If the user tries to withdraw more than ₹20,000:

Daily withdrawal limit exceeded!

Submission

Your submission should contain:

Problem Statement

Algorithm

Flowchart

Python Program

Sample Output

Test Cases

Challenge Solutions