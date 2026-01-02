import tkinter as tk

# Create main window
root = tk.Tk()
root.title("Basic Calculator")
root.geometry("300x400")
root.resizable(False, False)

# Entry box
entry = tk.Entry(root, font=("Arial", 20), borderwidth=5, relief="ridge", justify="right")
entry.pack(fill="both", ipadx=8, ipady=15, padx=10, pady=10)

# Function to add value
def button_click(value):
    entry.insert(tk.END, value)

# Function to clear screen
def clear():
    entry.delete(0, tk.END)

# Function to calculate result
def calculate():
    try:
        result = eval(entry.get())
        clear()
        entry.insert(0, result)
    except:
        clear()
        entry.insert(0, "Error")

# Buttons layout
buttons = [
    '7', '8', '9', '/',
    '4', '5', '6', '*',
    '1', '2', '3', '-',
    '0', '.', '=', '+'
]

frame = tk.Frame(root)
frame.pack()

row = 0
col = 0

for button in buttons:
    if button == "=":
        btn = tk.Button(frame, text=button, width=5, height=2, font=("Arial", 15),
                        command=calculate)
    else:
        btn = tk.Button(frame, text=button, width=5, height=2, font=("Arial", 15),
                        command=lambda b=button: button_click(b))
    
    btn.grid(row=row, column=col, padx=5, pady=5)
    col += 1

    if col > 3:
        col = 0
        row += 1

# Clear button
clear_btn = tk.Button(root, text="Clear", font=("Arial", 15), command=clear)
clear_btn.pack(fill="both", padx=10, pady=10)

root.mainloop()
