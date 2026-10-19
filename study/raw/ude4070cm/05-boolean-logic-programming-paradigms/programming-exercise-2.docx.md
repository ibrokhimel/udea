---
source_file: "UDE4070CM Fundamentals of Business Programming/05 Boolean Logic & Programming Paradigms/programming_exercise-2.docx"
module: "UDE4070CM Fundamentals of Business Programming"
week: "05 Boolean Logic & Programming Paradigms"
type: docx
info: "0 images"
sha256: 458d1fe3846237287b82792646a590859949929bc1861791ef2113931f695fb9
---

# programming_exercise-2.docx

### Programming Exercise: Online Shopping – Product Price Sorter

An online shopping website displays products to customers. The website developer wants to arrange product prices from the most expensive to the cheapest so customers can easily identify the premium products.

Your task is to develop a Python program that uses the Bubble Sort algorithm in descending order to arrange the product prices.

##### Given Data

Use the following list of product prices:

prices = [2499, 799, 3499, 1299, 599, 1999]

##### Tasks

Create a function named bubble_sort(prices).

Use len() to find the number of prices.

Use an outer for loop to control the passes.

Use an inner for loop to compare neighbouring prices.

If the current price is smaller than the next price, swap them.

Repeat the process until all prices are arranged from highest to lowest.

Return the sorted list.

Display the original prices and the sorted prices.

##### Expected Output

Original prices: [2499, 799, 3499, 1299, 599, 1999]

Prices from highest to lowest:

[3499, 2499, 1999, 1299, 799, 599]

##### Challenge

After sorting the prices, display:

The most expensive product price.

The cheapest product price.