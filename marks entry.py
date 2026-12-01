import tkinter as tk
from tkinter import ttk, messagebox

# Main Window
root = tk.Tk()
root.title("Student Marks Entry System")
root.geometry("950x650")
root.configure(bg="#F2F5FA")
root.resizable(False, False)

# Heading
title = tk.Label(
    root,
    text="STUDENT MARKS ENTRY SYSTEM",
    font=("Arial", 22, "bold"),
    bg="#F2F5FA",
    fg="#1E3A5F"
)
title.pack(pady=20)

# Form Frame
form_frame = tk.Frame(root, bg="white", padx=30, pady=20)
form_frame.pack(pady=10)

# Student Name
tk.Label(
    form_frame,
    text="Student Name",
    font=("Arial", 12),
    bg="white",
    width=15,
    anchor="w"
).grid(row=0, column=0, pady=10)

name_entry = tk.Entry(form_frame, font=("Arial", 12), width=30)
name_entry.grid(row=0, column=1, pady=10)

# Roll Number
tk.Label(
    form_frame,
    text="Roll Number",
    font=("Arial", 12),
    bg="white",
    width=15,
    anchor="w"
).grid(row=1, column=0, pady=10)

roll_entry = tk.Entry(form_frame, font=("Arial", 12), width=30)
roll_entry.grid(row=1, column=1, pady=10)

# Subject
tk.Label(
    form_frame,
    text="Subject",
    font=("Arial", 12),
    bg="white",
    width=15,
    anchor="w"
).grid(row=2, column=0, pady=10)

subject_combo = ttk.Combobox(
    form_frame,
    values=["Mathematics", "Economics", "DSA", "COA", ],
    font=("Arial", 12),
    width=28,
    state="readonly"
)
subject_combo.grid(row=2, column=1, pady=10)

# Obtained Marks
tk.Label(
    form_frame,
    text="Obtained Marks",
    font=("Arial", 12),
    bg="white",
    width=15,
    anchor="w"
).grid(row=3, column=0, pady=10)

marks_entry = tk.Entry(form_frame, font=("Arial", 12), width=30)
marks_entry.grid(row=3, column=1, pady=10)

# Total Marks
tk.Label(
    form_frame,
    text="Total Marks",
    font=("Arial", 12),
    bg="white",
    width=15,
    anchor="w"
).grid(row=4, column=0, pady=10)

total_entry = tk.Entry(form_frame, font=("Arial", 12), width=30)
total_entry.grid(row=4, column=1, pady=10)

# Table Frame
table_frame = tk.Frame(root, bg="#F2F5FA")
table_frame.pack(pady=15)

columns = ("Name", "Roll No", "Subject", "Obtained", "Total")

table = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings",
    height=8
)

for col in columns:
    table.heading(col, text=col)
    table.column(col, width=160, anchor="center")

table.pack()

# Add Marks Function
def add_marks():
    name = name_entry.get().strip()
    roll = roll_entry.get().strip()
    subject = subject_combo.get().strip()
    marks = marks_entry.get().strip()
    total = total_entry.get().strip()

    if not name or not roll or not subject or not marks or not total:
        messagebox.showwarning("Warning", "Please fill all fields!")
        return

    try:
        marks = float(marks)
        total = float(total)

        if total <= 0:
            messagebox.showerror("Error", "Total marks must be greater than 0!")
            return

        if marks < 0 or marks > total:
            messagebox.showerror(
                "Error",
                "Obtained marks must be between 0 and total marks!"
            )
            return

    except ValueError:
        messagebox.showerror(
            "Error",
            "Marks and total must be numeric values!"
        )
        return

    table.insert(
        "",
        tk.END,
        values=(name, roll, subject, marks, total)
    )

    messagebox.showinfo("Success", "Marks added successfully!")
    clear_form()

# Delete Function
def delete_record():
    selected = table.selection()

    if not selected:
        messagebox.showwarning("Warning", "Select a record first!")
        return

    for item in selected:
        table.delete(item)

# Clear Function
def clear_form():
    name_entry.delete(0, tk.END)
    roll_entry.delete(0, tk.END)
    subject_combo.set("")
    marks_entry.delete(0, tk.END)
    total_entry.delete(0, tk.END)

# Button Frame
button_frame = tk.Frame(root, bg="#F2F5FA")
button_frame.pack(pady=10)

tk.Button(
    button_frame,
    text="Add Marks",
    font=("Arial", 11, "bold"),
    bg="#1E3A5F",
    fg="white",
    width=15,
    command=add_marks
).grid(row=0, column=0, padx=10)

tk.Button(
    button_frame,
    text="Delete Record",
    font=("Arial", 11, "bold"),
    bg="#C0392B",
    fg="white",
    width=15,
    command=delete_record
).grid(row=0, column=1, padx=10)

tk.Button(
    button_frame,
    text="Clear",
    font=("Arial", 11, "bold"),
    bg="#E5A000",
    fg="white",
    width=15,
    command=clear_form
).grid(row=0, column=2, padx=10)

# Footer
tk.Label(
    root,
    text="Day 4 Challenge | Marks Entry Module",
    font=("Arial", 10),
    bg="#F2F5FA",
    fg="#777777"
).pack(side="bottom", pady=10)

root.mainloop()