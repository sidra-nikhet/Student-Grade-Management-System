import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
import os

# Database path (same folder as this Python file)
db_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "students.db")

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Create table if not exists
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    roll_no TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    class_name TEXT NOT NULL,
    section TEXT NOT NULL,
    email TEXT NOT NULL
)
""")
conn.commit()

# Main Window
root = tk.Tk()
root.title("Student Grade Management - Day 8")
root.geometry("1000x650")
root.configure(bg="#eaf2f8")

# Heading
title = tk.Label(
    root,
    text="UPDATE & DELETE STUDENT RECORDS",
    font=("Arial", 22, "bold"),
    bg="#eaf2f8",
    fg="#154360"
)
title.pack(pady=20)

subtitle = tk.Label(
    root,
    text="Day 8 - Student Grade Management System",
    font=("Arial", 12),
    bg="#eaf2f8",
    fg="#566573"
)
subtitle.pack()

# Main Frame
form_frame = tk.Frame(root, bg="white", bd=2, relief="ridge")
form_frame.pack(pady=20, padx=30, fill="x")

# Variables
roll_var = tk.StringVar()
name_var = tk.StringVar()
class_var = tk.StringVar()
section_var = tk.StringVar()
email_var = tk.StringVar()

# Search Roll Number
tk.Label(
    form_frame,
    text="Roll Number",
    font=("Arial", 11, "bold"),
    bg="white"
).grid(row=0, column=0, padx=15, pady=12, sticky="w")

roll_entry = tk.Entry(
    form_frame,
    textvariable=roll_var,
    font=("Arial", 11),
    width=25
)
roll_entry.grid(row=0, column=1, padx=10, pady=12)

# Search Button
search_btn = tk.Button(
    form_frame,
    text="Search Student",
    font=("Arial", 10, "bold"),
    bg="#3498db",
    fg="white",
    width=15,
    command=lambda: search_student()
)
search_btn.grid(row=0, column=2, padx=10, pady=12)

# Student Name
tk.Label(
    form_frame,
    text="Student Name",
    font=("Arial", 11, "bold"),
    bg="white"
).grid(row=1, column=0, padx=15, pady=10, sticky="w")

name_entry = tk.Entry(
    form_frame,
    textvariable=name_var,
    font=("Arial", 11),
    width=25
)
name_entry.grid(row=1, column=1, padx=10, pady=10)

# Class
tk.Label(
    form_frame,
    text="Class",
    font=("Arial", 11, "bold"),
    bg="white"
).grid(row=1, column=2, padx=15, pady=10, sticky="w")

class_entry = tk.Entry(
    form_frame,
    textvariable=class_var,
    font=("Arial", 11),
    width=25
)
class_entry.grid(row=1, column=3, padx=10, pady=10)

# Section
tk.Label(
    form_frame,
    text="Section",
    font=("Arial", 11, "bold"),
    bg="white"
).grid(row=2, column=0, padx=15, pady=10, sticky="w")

section_entry = tk.Entry(
    form_frame,
    textvariable=section_var,
    font=("Arial", 11),
    width=25
)
section_entry.grid(row=2, column=1, padx=10, pady=10)

# Email
tk.Label(
    form_frame,
    text="Email",
    font=("Arial", 11, "bold"),
    bg="white"
).grid(row=2, column=2, padx=15, pady=10, sticky="w")

email_entry = tk.Entry(
    form_frame,
    textvariable=email_var,
    font=("Arial", 11),
    width=25
)
email_entry.grid(row=2, column=3, padx=10, pady=10)


# Clear Form
def clear_form():
    roll_var.set("")
    name_var.set("")
    class_var.set("")
    section_var.set("")
    email_var.set("")

    roll_entry.focus()


# Search Student
def search_student():
    roll = roll_var.get().strip()

    if not roll:
        messagebox.showwarning("Warning", "Please enter Roll Number!")
        return

    cursor.execute("""
        SELECT roll_no, name, class_name, section, email
        FROM students
        WHERE roll_no = ?
    """, (roll,))

    student = cursor.fetchone()

    if student:
        roll_var.set(student[0])
        name_var.set(student[1])
        class_var.set(student[2])
        section_var.set(student[3])
        email_var.set(student[4])

        messagebox.showinfo("Success", "Student record found!")
    else:
        messagebox.showerror("Error", "Student not found!")
        clear_form()


# Update Student
def update_student():
    roll = roll_var.get().strip()
    name = name_var.get().strip()
    class_name = class_var.get().strip()
    section = section_var.get().strip()
    email = email_var.get().strip()

    if not roll:
        messagebox.showwarning("Warning", "Search a student first!")
        return

    if not name or not class_name or not section or not email:
        messagebox.showwarning("Warning", "Please fill all fields!")
        return

    confirm = messagebox.askyesno(
        "Confirm Update",
        "Are you sure you want to update this student record?"
    )

    if confirm:
        cursor.execute("""
            UPDATE students
            SET name = ?,
                class_name = ?,
                section = ?,
                email = ?
            WHERE roll_no = ?
        """, (name, class_name, section, email, roll))

        conn.commit()

        if cursor.rowcount > 0:
            messagebox.showinfo("Success", "Student record updated successfully!")
            load_students()
        else:
            messagebox.showerror("Error", "Record not found!")


# Delete Student
def delete_student():
    roll = roll_var.get().strip()

    if not roll:
        messagebox.showwarning("Warning", "Search a student first!")
        return

    confirm = messagebox.askyesno(
        "Confirm Delete",
        f"Are you sure you want to delete Roll Number {roll}?"
    )

    if confirm:
        cursor.execute("""
            DELETE FROM students
            WHERE roll_no = ?
        """, (roll,))

        conn.commit()

        if cursor.rowcount > 0:
            messagebox.showinfo("Success", "Student record deleted successfully!")
            clear_form()
            load_students()
        else:
            messagebox.showerror("Error", "Student record not found!")


# Load Students
def load_students():
    for item in tree.get_children():
        tree.delete(item)

    cursor.execute("""
        SELECT roll_no, name, class_name, section, email
        FROM students
    """)

    rows = cursor.fetchall()

    for row in rows:
        tree.insert("", "end", values=row)


# Button Frame
button_frame = tk.Frame(root, bg="#eaf2f8")
button_frame.pack(pady=10)

# Update Button
tk.Button(
    button_frame,
    text="Update Record",
    font=("Arial", 11, "bold"),
    bg="#27ae60",
    fg="white",
    width=16,
    command=update_student
).grid(row=0, column=0, padx=10)

# Delete Button
tk.Button(
    button_frame,
    text="Delete Record",
    font=("Arial", 11, "bold"),
    bg="#e74c3c",
    fg="white",
    width=16,
    command=delete_student
).grid(row=0, column=1, padx=10)

# Clear Button
tk.Button(
    button_frame,
    text="Clear",
    font=("Arial", 11, "bold"),
    bg="#7f8c8d",
    fg="white",
    width=16,
    command=clear_form
).grid(row=0, column=2, padx=10)

# Refresh Button
tk.Button(
    button_frame,
    text="Refresh Records",
    font=("Arial", 11, "bold"),
    bg="#8e44ad",
    fg="white",
    width=16,
    command=load_students
).grid(row=0, column=3, padx=10)


# Table Frame
table_frame = tk.Frame(root, bg="white")
table_frame.pack(padx=30, pady=15, fill="both", expand=True)

columns = ("Roll No", "Name", "Class", "Section", "Email")

tree = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings"
)

# Table headings
for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=150, anchor="center")

tree.pack(fill="both", expand=True)


# Select record from table
def select_record(event):
    selected = tree.focus()

    if selected:
        values = tree.item(selected, "values")

        roll_var.set(values[0])
        name_var.set(values[1])
        class_var.set(values[2])
        section_var.set(values[3])
        email_var.set(values[4])


tree.bind("<<TreeviewSelect>>", select_record)


# Load records on startup
load_students()

# Run Application
root.mainloop()

conn.close()