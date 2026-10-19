---
source_file: "UDE4070CM Fundamentals of Business Programming/01 Consolidating Python & Advanced Syntax/excercise_5.docx"
module: "UDE4070CM Fundamentals of Business Programming"
week: "01 Consolidating Python & Advanced Syntax"
type: docx
info: "0 images"
sha256: ba6fa933e02fc6ee108c5df3dd3144662f8521858e3f7c103456146765e8f625
---

# excercise_5.docx

Task 5: Write a Python program to calculate a taxi fare based on the distance travelled.

The program should:

Ask the user to enter the distance travelled in kilometres.

Store the taxi rate as $2.50 per kilometre.

Calculate the total taxi fare.

Display the distance and total fare.

Answer:

distance = float(input("Enter distance in km: "))

rate = 2.5

fare = distance * rate

print(f"Distance: {distance} km")

print(f"Taxi fare: ${fare}")