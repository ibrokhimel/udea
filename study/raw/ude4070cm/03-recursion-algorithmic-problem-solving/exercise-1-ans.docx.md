---
source_file: "UDE4070CM Fundamentals of Business Programming/03 Recursion & Algorithmic Problem Solving/exercise-1-ans.docx"
module: "UDE4070CM Fundamentals of Business Programming"
week: "03 Recursion & Algorithmic Problem Solving"
type: docx
info: "0 images"
sha256: 4d2e80599d3a05d0786598970cce5244f6d82a125f98bf40748727127de955e3
---

# exercise-1-ans.docx

Exercise: Mobile Data Usage Tracker

Write a Python program to track a user's mobile data usage for 7 days.

A user has a monthly data limit of 20 GB.

Task

Your program should ask the user to enter the amount of mobile data used for each of the 7 days.

After collecting the data, the program should:

Calculate the total data usage.

Calculate the average daily usage.

Find the day with the highest data usage.

Display the highest amount of data used.

Calculate the remaining data from the 20 GB monthly limit.

If the user has already used more than 20 GB, display:

Monthly data limit exceeded!

Otherwise, display:

Monthly data limit not exceeded.

Challenge

The program should also predict whether the user will exceed the monthly limit.

Use the average daily usage to predict the approximate usage for 30 days.

For example:

Predicted Monthly Usage = Average Daily Usage × 30

If the predicted usage is greater than 20 GB, display:

Warning: You may exceed your monthly data limit!

Otherwise, display:

You are unlikely to exceed your monthly data limit.

Part 1 — Identify the Inputs

Write down all the inputs required by your program.

1. ______________________________

2. ______________________________

Part 2 — Identify the Outputs

What information should your program display?

1. ______________________________

2. ______________________________

3. ______________________________

4. ______________________________

5. ______________________________

Part 3 — Write the Algorithm

Write the solution as a sequence of clear steps.

Step 1: ______________________________________

Step 2: ______________________________________

Step 3: ______________________________________

Step 4: ______________________________________

Step 5: ______________________________________

Step 6: ______________________________________

Step 7: ______________________________________

Step 8: ______________________________________

Part 4 — Write the Pseudocode

Write pseudocode for your solution.

START

____________________________________

____________________________________

FOR ________________________________

__________________________________

__________________________________

IF ________________________________

________________________________

END IF

END FOR

____________________________________

____________________________________

IF _________________________________

____________________________

monthly_limit = 20

total_usage = 0

highest_usage = 0

highest_day = 0

for day in range(1, 8):

usage = float(input("Enter data used on Day " + str(day) + " (GB): "))

total_usage = total_usage + usage

if usage > highest_usage:

highest_usage = usage

highest_day = day

# Calculate average

average_usage = total_usage / 7

# Calculate remaining data

remaining_data = monthly_limit - total_usage

# Display report

print("\n========== DATA USAGE REPORT ==========")

print("Total Usage:", round(total_usage, 2), "GB")

print("Average Daily Usage:", round(average_usage, 2), "GB")

print("Highest Usage:", round(highest_usage, 2), "GB")

print("Highest Usage Day: Day", highest_day)

print("Remaining Data:", round(remaining_data, 2), "GB")

# Check monthly limit

if total_usage > monthly_limit:

print("WARNING: Monthly data limit exceeded!")

else:

print("Monthly data limit not exceeded.")

# Predict monthly usage

predicted_monthly_usage = average_usage * 30

print("\n========== PREDICTION ==========")

print("Predicted Monthly Usage:",

round(predicted_monthly_usage, 2), "GB")

# Prediction warning

if predicted_monthly_usage > monthly_limit:

print("Warning: You may exceed your monthly data limit!")

else:

print("You are unlikely to exceed your monthly data limit.")