import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

# Database Connection
conn = sqlite3.connect("students.db")
cursor = conn.cursor()

# Create Table if not exists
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
root.title("Student Search System")
root.geometry("950x600")
root.configure(bg="#F2F5FA")
root.resizable(False, False)

# Heading
title = tk.Label(
    root,
    text="STUDENT SEARCH SYSTEM",
    font=("Arial", 24, "bold"),
    bg="#F2F5FA",
    fg="#1E3A5F"
)
title.pack(pady=25)

subtitle = tk.Label(
    root,
    text="Search Student Records by Name or Roll Number",
    font=("Arial", 11),
    bg="#F2F5FA",
    fg="#666666"
)
subtitle.pack(pady=5)

# Search Frame
search_frame = tk.Frame(root, bg="white", padx=25, pady=20)
search_frame.pack(pady=20)

tk.Label(
    search_frame,
    text="Search Student",
    font=("Arial", 12, "bold"),
    bg="white"
).grid(row=0, column=0, padx=10)

search_entry = tk.Entry(
    search_frame,
    font=("Arial", 12),
    width=30
)
search_entry.grid(row=0, column=1, padx=10)

# Table Frame
table_frame = tk.Frame(root, bg="#F2F5FA")
table_frame.pack(pady=20)

columns = ("Roll No", "Name", "Class", "Section", "Email")

table = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings",
    height=12
)

for col in columns:
    table.heading(col, text=col)
    table.column(col, width=170, anchor="center")

table.pack()

# Search Function
def search_student():
    search_value = search_entry.get().strip()

    if search_value == "":
        messagebox.showwarning(
            "Warning",
            "Please enter Name or Roll Number!"
        )
        return

    # Clear previous results
    for item in table.get_children():
        table.delete(item)

    cursor.execute("""
        SELECT * FROM students
        WHERE roll_no = ? OR name LIKE ?
    """, (search_value, f"%{search_value}%"))

    records = cursor.fetchall()

    if records:
        for row in records:
            table.insert("", tk.END, values=row)

        messagebox.showinfo(
            "Search Result",
            f"{len(records)} record(s) found!"
        )
    else:
        messagebox.showinfo(
            "Not Found",
            "No student record found!"
        )

# Show All Function
def show_all_students():
    for item in table.get_children():
        table.delete(item)

    cursor.execute("SELECT * FROM students")
    records = cursor.fetchall()

    for row in records:
        table.insert("", tk.END, values=row)

    messagebox.showinfo(
        "Records",
        f"Total students found: {len(records)}"
    )

# Clear Function
def clear_search():
    search_entry.delete(0, tk.END)

    for item in table.get_children():
        table.delete(item)

# Button Frame
button_frame = tk.Frame(root, bg="#F2F5FA")
button_frame.pack(pady=15)

# Search Button
tk.Button(
    button_frame,
    text="Search",
    font=("Arial", 11, "bold"),
    bg="#1E3A5F",
    fg="white",
    width=15,
    command=search_student,
    cursor="hand2"
).grid(row=0, column=0, padx=10)

# Show All Button
tk.Button(
    button_frame,
    text="Show All",
    font=("Arial", 11, "bold"),
    bg="#287A55",
    fg="white",
    width=15,
    command=show_all_students,
    cursor="hand2"
).grid(row=0, column=1, padx=10)

# Clear Button
tk.Button(
    button_frame,
    text="Clear",
    font=("Arial", 11, "bold"),
    bg="#E5A000",
    fg="white",
    width=15,
    command=clear_search,
    cursor="hand2"
).grid(row=0, column=2, padx=10)

# Footer
tk.Label(
    root,
    text="Day 7 Challenge | Student Search Module",
    font=("Arial", 10),
    bg="#F2F5FA",
    fg="#777777"
).pack(side="bottom", pady=10)

root.mainloop()

conn.close()