---
source_file: "UDE4070CM Fundamentals of Business Programming/04 Error Handling & Robust Programming/exercise9.docx"
module: "UDE4070CM Fundamentals of Business Programming"
week: "04 Error Handling & Robust Programming"
type: docx
info: "0 images"
sha256: 8fdc26c15dae76a66442cc86a2c43f334c5bb646ca9799696f7828ebc1b49405
---

# exercise9.docx

Exercise: Food Delivery Order Finder

Create a simple Python Tkinter Windows application that allows a delivery company to search for a customer's order using the Order ID.

You must use the Linear Search algorithm.

Scenario

A food delivery company has the following orders:

Order IDs:

1001

1002

1003

1004

1005

1006

1007

Each order has a customer name and food item.

| Order ID | Customer | Food |
|---|---|---|
| 1001 | Ali | Pizza |
| 1002 | Sara | Burger |
| 1003 | John | Fried Chicken |
| 1004 | Aisha | Pasta |
| 1005 | David | Biryani |
| 1006 | Maria | Sandwich |
| 1007 | Ahmed | Shawarma |

Your Task

Create a Tkinter application like this:

+--------------------------------------+

|      🍕 FOOD DELIVERY SYSTEM         |

|                                      |

| Enter Order ID:                      |

| [______________]                     |

|                                      |

|        [ Search Order ]              |

|                                      |

| Customer: Sara                        |

| Food: Burger                          |

| Order Found!                          |

+--------------------------------------+

Example 1

User enters:

1004

The application should display:

✓ Order Found!

Customer: Aisha

Food: Pasta

Position: 4

Example 2

User enters:

1007

Display:

✓ Order Found!

Customer: Ahmed

Food: Shawarma

Position: 7

Example 3

User enters:

1010

Display:

✗ Order Not Found!

# Create window

window = tk.Tk()

window.title("Food Delivery System")

window.geometry("400x350")

# Title

title_label = tk.Label(

window,

text="🍕 FOOD DELIVERY SYSTEM",

font=("Arial", 18, "bold")

)

title_label.pack(pady=20)

# Order ID

order_label = tk.Label(

window,

text="Enter Order ID:",

font=("Arial", 12)

)

order_label.pack()

order_entry = tk.Entry(

window,

font=("Arial", 14),

width=20

)

order_entry.pack(pady=10)

# Search button

search_button = tk.Button(

window,

text="Search Order",

font=("Arial", 12, "bold"),

command=search_order

)

search_button.pack(pady=10)

# Clear button

clear_button = tk.Button(

window,

text="Clear",

font=("Arial", 11),

command=clear

)

clear_button.pack()

# Result

result_label = tk.Label(

window,

text="",

font=("Arial", 12),

justify="left"

)

result_label.pack(pady=20)

window.mainloop()