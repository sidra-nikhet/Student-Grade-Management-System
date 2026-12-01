import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

# ================= DATABASE CONNECTION =================

conn = sqlite3.connect("students.db")
cursor = conn.cursor()

# Create Table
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

# ================= MAIN WINDOW =================

root = tk.Tk()
root.title("Student Database Management")
root.geometry("900x600")
root.configure(bg="#F2F5FA")
root.resizable(False, False)

# ================= HEADING =================

title = tk.Label(
    root,
    text="STUDENT DATABASE MANAGEMENT",
    font=("Arial", 22, "bold"),
    bg="#F2F5FA",
    fg="#1E3A5F"
)
title.pack(pady=20)

# ================= FORM FRAME =================

form_frame = tk.Frame(root, bg="white", padx=30, pady=20)
form_frame.pack(pady=10)

labels = ["Roll Number", "Student Name", "Class", "Section", "Email"]
entries = {}

for i, label_text in enumerate(labels):

    tk.Label(
        form_frame,
        text=label_text,
        font=("Arial", 12),
        bg="white",
        width=15,
        anchor="w"
    ).grid(row=i, column=0, pady=8)

    entry = tk.Entry(form_frame, font=("Arial", 12), width=30)
    entry.grid(row=i, column=1, pady=8)

    entries[label_text] = entry

# ================= TABLE =================

table_frame = tk.Frame(root, bg="#F2F5FA")
table_frame.pack(pady=10)

columns = ("Roll No", "Name", "Class", "Section", "Email")

table = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings",
    height=8
)

for col in columns:
    table.heading(col, text=col)
    table.column(col, width=150, anchor="center")

table.pack()

# ================= CLEAR FUNCTION =================

def clear_form():
    for entry in entries.values():
        entry.delete(0, tk.END)

# ================= INSERT FUNCTION =================

def add_student():

    roll = entries["Roll Number"].get().strip()
    name = entries["Student Name"].get().strip()
    class_name = entries["Class"].get().strip()
    section = entries["Section"].get().strip()
    email = entries["Email"].get().strip()

    if not roll or not name or not class_name or not section or not email:
        messagebox.showwarning("Warning", "Please fill all fields!")
        return

    try:
        cursor.execute("""
        INSERT INTO students (roll_no, name, class_name, section, email)
        VALUES (?, ?, ?, ?, ?)
        """, (roll, name, class_name, section, email))

        conn.commit()

        messagebox.showinfo("Success", "Student saved in database!")

        clear_form()
        load_students()

    except sqlite3.IntegrityError:
        messagebox.showerror("Error", "Roll Number already exists!")

# ================= FETCH FUNCTION =================

def load_students():

    # Clear existing rows from GUI
    for item in table.get_children():
        table.delete(item)

    cursor.execute("SELECT * FROM students")
    records = cursor.fetchall()

    for row in records:
        table.insert("", tk.END, values=row)

# ================= BUTTON FRAME =================

button_frame = tk.Frame(root, bg="#F2F5FA")
button_frame.pack(pady=15)

tk.Button(
    button_frame,
    text="Add Student",
    font=("Arial", 11, "bold"),
    bg="#1E3A5F",
    fg="white",
    width=15,
    command=add_student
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

tk.Button(
    button_frame,
    text="Refresh Records",
    font=("Arial", 11, "bold"),
    bg="#287A55",
    fg="white",
    width=15,
    command=load_students
).grid(row=0, column=2, padx=10)

# ================= FOOTER =================

tk.Label(
    root,
    text="Day 6 Challenge | SQLite Database Connectivity",
    font=("Arial", 10),
    bg="#F2F5FA",
    fg="#777777"
).pack(side="bottom", pady=10)

# Load records at startup
load_students()

root.mainloop()

# Close database connection when application exits
conn.close()