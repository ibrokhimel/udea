---
source_file: "UDE4070CM Fundamentals of Business Programming/05 Boolean Logic & Programming Paradigms/programming_exercise-1.docx"
module: "UDE4070CM Fundamentals of Business Programming"
week: "05 Boolean Logic & Programming Paradigms"
type: docx
info: "0 images"
sha256: 2d4ef3fe00728b20d6d8d424be22bb5efd3eacf6dffd572965d1cea692126041
---

# programming_exercise-1.docx

Programming Exercise: Gaming Tournament Leader Board Finder

Scenario:

Your university is organising an esports gaming tournament. The players' scores are stored in ascending order. You have been asked to develop a Python program that allows players to search for their scores on the leaderboard using the Binary Search Algorithm.

Given Data

Use the following list of sorted scores:

scores = [120, 250, 380, 450, 520, 610, 750, 880, 950, 1200]

Tasks

Create a function named binary_search(scores, target) that accepts a list of scores and the score to search for.

Initialise the low and high variables to represent the search boundaries.

Use a while loop to calculate the middle index and compare the middle score with the target.

If the target is found, return its index.

If the target is greater than the middle score, continue searching the right half of the list.

If the target is smaller than the middle score, continue searching the left half of the list.

If the target is not found, return -1.

Ask the user to enter a score and display an appropriate message indicating whether the score was found.

Expected Output

Example 1: Score found

Enter the score to search: 750

Congratulations! Score found.

Score: 750

Index: 6

Example 2: Score not found

Enter the score to search: 700

Score not found on the leaderboard!

Challenge

Modify the program to count and display the number of iterations required to find the target score.