
import tkinter as tk
from tkinter import ttk, messagebox

root = tk.Tk()
root.title("My Advanced Calculator")
root.geometry("400x650")
root.resizable(False, False)

# 1. Label
title = tk.Label(
    root,
    text="MY CALCULATOR",
    font=("Arial", 18, "bold"),
    fg="blue"
)
title.pack(pady=10)

# 2. Entry
tk.Label(root, text="Enter Number 1").pack()
num1 = tk.Entry(root, font=("Arial", 12))
num1.pack(pady=5)

# 3. Entry
tk.Label(root, text="Enter Number 2").pack()
num2 = tk.Entry(root, font=("Arial", 12))
num2.pack(pady=5)

# 4. Combobox
tk.Label(root, text="Select Operation").pack()
operation = ttk.Combobox(
    root,
    values=["Addition", "Subtraction",
            "Multiplication", "Division"],
    state="readonly"
)
operation.current(0)
operation.pack(pady=5)

# 5. Checkbutton
show_details = tk.BooleanVar(value=True)
tk.Checkbutton(
    root,
    text="Show calculation details",
    variable=show_details
).pack()

# 6. Radiobutton
choice = tk.StringVar(value="Normal")
tk.Label(root, text="Result Style").pack()

tk.Radiobutton(
    root, text="Normal",
    variable=choice, value="Normal"
).pack()

tk.Radiobutton(
    root, text="Bold",
    variable=choice, value="Bold"
).pack()

# 7. Scale
tk.Label(root, text="Font Size").pack()
font_size = tk.Scale(
    root, from_=10, to=25,
    orient=tk.HORIZONTAL
)
font_size.set(14)
font_size.pack()

# 8. Spinbox
tk.Label(root, text="Decimal Places").pack()
decimal = tk.Spinbox(
    root, from_=0, to=5,
    width=10
)
decimal.pack(pady=5)

# Result function
def calculate():
    try:
        v1 = float(num1.get())
        v2 = float(num2.get())

        op = operation.get()

        if op == "Addition":
            result = v1 + v2
        elif op == "Subtraction":
            result = v1 - v2
        elif op == "Multiplication":
            result = v1 * v2
        else:
            if v2 == 0:
                messagebox.showerror(
                    "Error", "Cannot divide by zero"
                )
                return
            result = v1 / v2

        result_text = round(result, int(decimal.get()))

        res.config(
            text="Result = " + str(result_text),
            font=("Arial", int(font_size.get()),
                  "bold" if choice.get() == "Bold" else "normal")
        )

        if show_details.get():
            details.insert(
                tk.END,
                f"{v1} {op} {v2} = {result_text}\n"
            )

    except ValueError:
        messagebox.showerror(
            "Invalid Input",
            "Please enter valid numbers!"
        )

# 9. Button
login_btn = tk.Button(
    root,
    text="Calculate",
    command=calculate,
    bg="green",
    fg="white",
    font=("Arial", 12, "bold")
)
login_btn.pack(pady=10)

# 10. Label
res = tk.Label(
    root,
    text="Result will appear here",
    font=("Arial", 14)
)
res.pack(pady=5)

# 11. Text widget
tk.Label(root, text="Calculation History").pack()
details = tk.Text(root, height=5, width=40)
details.pack(pady=5)

# 12. Listbox
tk.Label(root, text="Available Operations").pack()
operations_list = tk.Listbox(root, height=4)
for item in ["Addition", "Subtraction",
             "Multiplication", "Division"]:
    operations_list.insert(tk.END, item)
operations_list.pack(pady=5)

# 13. Clear Button
def clear():
    num1.delete(0, tk.END)
    num2.delete(0, tk.END)
    res.config(text="Result will appear here")
    details.delete("1.0", tk.END)

clear_btn = tk.Button(
    root, text="Clear",
    command=clear,
    bg="red", fg="white"
)
clear_btn.pack(pady=5)

# 14. Message Label
footer = tk.Label(
    root,
    text="Created using Python Tkinter",
    fg="gray"
)
footer.pack(pady=5)

root.mainloop()

