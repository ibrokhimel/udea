---
source_file: "UDE4070CM Fundamentals of Business Programming/01 Consolidating Python & Advanced Syntax/excercise_6.docx"
module: "UDE4070CM Fundamentals of Business Programming"
week: "01 Consolidating Python & Advanced Syntax"
type: docx
info: "0 images"
sha256: 207342b9a3da9c55015b474364ce7cf3ef25b4ea01f33b347b205e374cdf0a2c
---

# excercise_6.docx

Task 6: Create a Welcome Application

Task

Create a simple Tkinter Welcome Application for your university.

Your application should have the following requirements:

Import the Tkinter library using tk as the short name.

Create a main window.

Set the window title to "My First GUI Application".

Set the window size to 400 × 300.

Change the window background color to lightgreen.

Create a Label displaying:
"Welcome to Python GUI!"

Set the label font to Arial, size 22.

Set the text color to blue.

Set the label background color to white.

Place the label in the window with 30 pixels of vertical padding.

Keep the application running using mainloop().

Answer:

import tkinter as tk

window=tk.Tk()

window.title("udea")

window.geometry("300x300")
window.configure(bg="lightblue")
Message = tk.Label(
    window,
    text="Welcome!",
    font=("Arial", 20),
    fg="red",bg="yellow"
)
Message.pack(pady=50)

window.mainloop()