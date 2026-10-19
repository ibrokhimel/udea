---
source_file: "UDE4070CM Fundamentals of Business Programming/05 Boolean Logic & Programming Paradigms/programming_exercise-3.docx"
module: "UDE4070CM Fundamentals of Business Programming"
week: "05 Boolean Logic & Programming Paradigms"
type: docx
info: "0 images"
sha256: 498723d62ba18dfd6eb6e2ee4e4533d6ccf93b1086f8949e44575fdf709ec154
---

# programming_exercise-3.docx

### Programming Exercise: Food Delivery – Delivery Time Organizer

A food delivery company receives orders with different estimated delivery times. The manager wants to arrange these times from the shortest to the longest to help identify which orders are expected to arrive first.

Write a Python program using the Selection Sort algorithm to sort the delivery times in ascending order.

##### Given Data

delivery_times = [35, 12, 28, 8, 45, 18, 15]

The values represent delivery times in minutes.

##### Tasks

Create a function named selection_sort(items).

Find the number of elements using len().

Use an outer for loop to select the current position.

Assume the current position contains the smallest value by setting min_index = i.

Use an inner for loop to find the smallest value in the remaining unsorted portion.

Update min_index whenever a smaller delivery time is found.

After the inner loop finishes, swap the smallest value with the value at the current position.

Return the sorted list and display the result.

##### Expected Output

Original delivery times: [35, 12, 28, 8, 45, 18, 15]

Delivery times from shortest to longest:

[8, 12, 15, 18, 28, 35, 45]

##### Bonus Challenge

After sorting the list, display:

The shortest delivery time.

The longest delivery time.

The average delivery time.