---
source_file: "UDE4070CM Fundamentals of Business Programming/04 Error Handling & Robust Programming/exercise8.docx"
module: "UDE4070CM Fundamentals of Business Programming"
week: "04 Error Handling & Robust Programming"
type: docx
info: "0 images"
sha256: 37cd386cf8a07ef39e1eb80ca072a042ad22f214aeb5d0e5e73bd969d877143a
---

# exercise8.docx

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