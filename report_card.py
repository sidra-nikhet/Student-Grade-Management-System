import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
import os

# Database Connection
db_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "students.db")
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Main Window
root = tk.Tk()
root.title("Student Report Card Generator - Day 9")
root.geometry("950x700")
root.configure(bg="#eaf2f8")

# Title
title = tk.Label(
    root,
    text="STUDENT REPORT CARD",
    font=("Arial", 24, "bold"),
    bg="#eaf2f8",
    fg="#154360"
)
title.pack(pady=15)

subtitle = tk.Label(
    root,
    text="Day 9 - Report Card Generator",
    font=("Arial", 12),
    bg="#eaf2f8",
    fg="#566573"
)
subtitle.pack()

# Main Frame
main_frame = tk.Frame(root, bg="white", bd=2, relief="ridge")
main_frame.pack(padx=30, pady=20, fill="x")

# Variables
roll_var = tk.StringVar()
name_var = tk.StringVar()
class_var = tk.StringVar()
section_var = tk.StringVar()

python_var = tk.StringVar()
dbms_var = tk.StringVar()
math_var = tk.StringVar()

# Student Details Heading
tk.Label(
    main_frame,
    text="Student Details",
    font=("Arial", 15, "bold"),
    bg="white",
    fg="#154360"
).grid(row=0, column=0, columnspan=4, pady=15)

# Roll Number
tk.Label(
    main_frame, text="Roll Number",
    font=("Arial", 11, "bold"),
    bg="white"
).grid(row=1, column=0, padx=15, pady=10, sticky="w")

roll_entry = tk.Entry(
    main_frame, textvariable=roll_var,
    font=("Arial", 11), width=22
)
roll_entry.grid(row=1, column=1, padx=10, pady=10)

# Search Button
tk.Button(
    main_frame,
    text="Search Student",
    font=("Arial", 10, "bold"),
    bg="#3498db",
    fg="white",
    command=lambda: search_student()
).grid(row=1, column=2, padx=10, pady=10)

# Name
tk.Label(
    main_frame, text="Student Name",
    font=("Arial", 11, "bold"),
    bg="white"
).grid(row=2, column=0, padx=15, pady=10, sticky="w")

tk.Entry(
    main_frame, textvariable=name_var,
    font=("Arial", 11), width=22,
    state="readonly"
).grid(row=2, column=1, padx=10, pady=10)

# Class
tk.Label(
    main_frame, text="Class",
    font=("Arial", 11, "bold"),
    bg="white"
).grid(row=2, column=2, padx=15, pady=10, sticky="w")

tk.Entry(
    main_frame, textvariable=class_var,
    font=("Arial", 11), width=22,
    state="readonly"
).grid(row=2, column=3, padx=10, pady=10)

# Section
tk.Label(
    main_frame, text="Section",
    font=("Arial", 11, "bold"),
    bg="white"
).grid(row=3, column=0, padx=15, pady=10, sticky="w")

tk.Entry(
    main_frame, textvariable=section_var,
    font=("Arial", 11), width=22,
    state="readonly"
).grid(row=3, column=1, padx=10, pady=10)

# Marks Heading
tk.Label(
    main_frame,
    text="Enter Subject Marks (Out of 100)",
    font=("Arial", 15, "bold"),
    bg="white",
    fg="#154360"
).grid(row=4, column=0, columnspan=4, pady=15)

# Python Marks
tk.Label(
    main_frame, text="Python",
    font=("Arial", 11, "bold"),
    bg="white"
).grid(row=5, column=0, padx=15, pady=10, sticky="w")

tk.Entry(
    main_frame, textvariable=python_var,
    font=("Arial", 11), width=22
).grid(row=5, column=1, padx=10, pady=10)

# DBMS Marks
tk.Label(
    main_frame, text="DBMS",
    font=("Arial", 11, "bold"),
    bg="white"
).grid(row=5, column=2, padx=15, pady=10, sticky="w")

tk.Entry(
    main_frame, textvariable=dbms_var,
    font=("Arial", 11), width=22
).grid(row=5, column=3, padx=10, pady=10)

# Mathematics Marks
tk.Label(
    main_frame, text="Mathematics",
    font=("Arial", 11, "bold"),
    bg="white"
).grid(row=6, column=0, padx=15, pady=10, sticky="w")

tk.Entry(
    main_frame, textvariable=math_var,
    font=("Arial", 11), width=22
).grid(row=6, column=1, padx=10, pady=10)


# Search Student
def search_student():
    roll = roll_var.get().strip()

    if not roll:
        messagebox.showwarning("Warning", "Enter Roll Number!")
        return

    cursor.execute("""
        SELECT roll_no, name, class_name, section
        FROM students
        WHERE roll_no = ?
    """, (roll,))

    student = cursor.fetchone()

    if student:
        roll_var.set(student[0])
        name_var.set(student[1])
        class_var.set(student[2])
        section_var.set(student[3])

        messagebox.showinfo("Success", "Student found!")
    else:
        messagebox.showerror("Error", "Student not found!")

        name_var.set("")
        class_var.set("")
        section_var.set("")


# Generate Report Card
def generate_report():
    if not roll_var.get().strip() or not name_var.get().strip():
        messagebox.showwarning(
            "Warning",
            "Please search a student first!"
        )
        return

    try:
        m1 = float(python_var.get())
        m2 = float(dbms_var.get())
        m3 = float(math_var.get())

    except ValueError:
        messagebox.showerror(
            "Error",
            "Please enter valid marks in all subjects!"
        )
        return

    if not all(0 <= mark <= 100 for mark in (m1, m2, m3)):
        messagebox.showerror(
            "Error",
            "Marks must be between 0 and 100!"
        )
        return

    total = m1 + m2 + m3
    percentage = total / 3

    # Grade Calculation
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
    if all(mark >= 33 for mark in (m1, m2, m3)):
        status = "PASS"
    else:
        status = "FAIL"

    # Display Report
    report_text = f"""
========================================
           STUDENT REPORT CARD
========================================

Roll Number : {roll_var.get()}
Student Name: {name_var.get()}
Class      : {class_var.get()}
Section     : {section_var.get()}

----------------------------------------
SUBJECT          MARKS       OUT OF
----------------------------------------
Python           {m1}         100
DBMS             {m2}         100
Mathematics      {m3}         100
----------------------------------------

Total Marks      : {total} / 300
Percentage       : {percentage:.2f}%
Grade           : {grade}
Result           : {status}

========================================
"""

    report_window = tk.Toplevel(root)
    report_window.title("Generated Report Card")
    report_window.geometry("480x550")
    report_window.configure(bg="white")

    tk.Label(
        report_window,
        text="REPORT CARD",
        font=("Arial", 20, "bold"),
        bg="white",
        fg="#154360"
    ).pack(pady=15)

    report_box = tk.Text(
        report_window,
        font=("Consolas", 12),
        width=48,
        height=23,
        bg="#f8f9f9"
    )
    report_box.pack(padx=15, pady=10)

    report_box.insert("1.0", report_text)
    report_box.config(state="disabled")


# Clear Form
def clear_form():
    roll_var.set("")
    name_var.set("")
    class_var.set("")
    section_var.set("")

    python_var.set("")
    dbms_var.set("")
    math_var.set("")

    roll_entry.focus()


# Buttons
button_frame = tk.Frame(root, bg="#eaf2f8")
button_frame.pack(pady=15)

tk.Button(
    button_frame,
    text="Generate Report Card",
    font=("Arial", 11, "bold"),
    bg="#27ae60",
    fg="white",
    width=22,
    command=generate_report
).grid(row=0, column=0, padx=10)

tk.Button(
    button_frame,
    text="Clear",
    font=("Arial", 11, "bold"),
    bg="#7f8c8d",
    fg="white",
    width=15,
    command=clear_form
).grid(row=0, column=1, padx=10)


# Footer
tk.Label(
    root,
    text="Student Grade Management System | Day 9",
    font=("Arial", 10),
    bg="#eaf2f8",
    fg="#566573"
).pack(side="bottom", pady=10)

root.mainloop()
conn.close()