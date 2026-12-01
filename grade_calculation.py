import tkinter as tk
from tkinter import ttk, messagebox

# Main Window
root = tk.Tk()
root.title("Grade Calculation System")
root.geometry("950x650")
root.configure(bg="#F2F5FA")
root.resizable(False, False)

# Heading
title = tk.Label(
    root,
    text="STUDENT GRADE CALCULATION SYSTEM",
    font=("Arial", 22, "bold"),
    bg="#F2F5FA",
    fg="#1E3A5F"
)
title.pack(pady=20)

# Form Frame
form_frame = tk.Frame(root, bg="white", padx=30, pady=20)
form_frame.pack(pady=10)

# Student Name
tk.Label(form_frame, text="Student Name", font=("Arial", 12),
         bg="white", width=15, anchor="w").grid(row=0, column=0, pady=10)

name_entry = tk.Entry(form_frame, font=("Arial", 12), width=25)
name_entry.grid(row=0, column=1, pady=10)

# Roll Number
tk.Label(form_frame, text="Roll Number", font=("Arial", 12),
         bg="white", width=15, anchor="w").grid(row=1, column=0, pady=10)

roll_entry = tk.Entry(form_frame, font=("Arial", 12), width=25)
roll_entry.grid(row=1, column=1, pady=10)

# Marks Entry
tk.Label(form_frame, text="Subject 1 Marks", font=("Arial", 12),
         bg="white", width=15, anchor="w").grid(row=2, column=0, pady=10)

mark1_entry = tk.Entry(form_frame, font=("Arial", 12), width=25)
mark1_entry.grid(row=2, column=1, pady=10)

tk.Label(form_frame, text="Subject 2 Marks", font=("Arial", 12),
         bg="white", width=15, anchor="w").grid(row=3, column=0, pady=10)

mark2_entry = tk.Entry(form_frame, font=("Arial", 12), width=25)
mark2_entry.grid(row=3, column=1, pady=10)

tk.Label(form_frame, text="Subject 3 Marks", font=("Arial", 12),
         bg="white", width=15, anchor="w").grid(row=4, column=0, pady=10)

mark3_entry = tk.Entry(form_frame, font=("Arial", 12), width=25)
mark3_entry.grid(row=4, column=1, pady=10)

# Result Table
columns = ("Name", "Roll No", "Total", "Percentage", "Grade", "Status")

table_frame = tk.Frame(root, bg="#F2F5FA")
table_frame.pack(pady=15)

table = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings",
    height=7
)

for col in columns:
    table.heading(col, text=col)
    table.column(col, width=140, anchor="center")

table.pack()

# Grade Calculation Function
def calculate_grade():
    name = name_entry.get().strip()
    roll = roll_entry.get().strip()

    if not name or not roll:
        messagebox.showwarning("Warning", "Please enter name and roll number!")
        return

    try:
        m1 = float(mark1_entry.get())
        m2 = float(mark2_entry.get())
        m3 = float(mark3_entry.get())

        # Validation
        if any(mark < 0 or mark > 100 for mark in [m1, m2, m3]):
            messagebox.showerror("Error", "Marks must be between 0 and 100!")
            return

        # Calculation
        total = m1 + m2 + m3
        percentage = total / 3

        # Grade Logic
        if percentage >= 90:
            grade = "A+"
        elif percentage >= 80:
            grade = "A"
        elif percentage >= 70:
            grade = "B"
        elif percentage >= 60:
            grade = "C"
        elif percentage >= 50:
            grade = "D"
        else:
            grade = "F"

        # Pass / Fail
        if all(mark >= 33 for mark in [m1, m2, m3]):
            status = "Pass"
        else:
            status = "Fail"

        # Insert Result
        table.insert(
            "",
            tk.END,
            values=(name, roll, total, f"{percentage:.2f}%", grade, status)
        )

        messagebox.showinfo(
            "Result Calculated",
            f"Student: {name}\n"
            f"Total: {total}/300\n"
            f"Percentage: {percentage:.2f}%\n"
            f"Grade: {grade}\n"
            f"Status: {status}"
        )

    except ValueError:
        messagebox.showerror("Error", "Please enter valid numeric marks!")

# Clear Function
def clear_form():
    name_entry.delete(0, tk.END)
    roll_entry.delete(0, tk.END)
    mark1_entry.delete(0, tk.END)
    mark2_entry.delete(0, tk.END)
    mark3_entry.delete(0, tk.END)

# Button Frame
button_frame = tk.Frame(root, bg="#F2F5FA")
button_frame.pack(pady=10)

tk.Button(
    button_frame,
    text="Calculate Grade",
    font=("Arial", 11, "bold"),
    bg="#1E3A5F",
    fg="white",
    width=18,
    command=calculate_grade
).grid(row=0, column=0, padx=10)

tk.Button(
    button_frame,
    text="Clear",
    font=("Arial", 11, "bold"),
    bg="#E5A000",
    fg="white",
    width=15,
    command=clear_form
).grid(row=0, column=1, padx=10)

# Footer
tk.Label(
    root,
    text="Day 5 Challenge | Grade Calculation Module",
    font=("Arial", 10),
    bg="#F2F5FA",
    fg="#777777"
).pack(side="bottom", pady=10)

root.mainloop()