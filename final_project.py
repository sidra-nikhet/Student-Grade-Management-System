import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
import os

# ================= DATABASE =================

db_path = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "students.db"
)

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    roll_no TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    class_name TEXT NOT NULL,
    section TEXT NOT NULL,
    email TEXT NOT NULL
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS marks (
    roll_no TEXT PRIMARY KEY,
    python REAL NOT NULL,
    dbms REAL NOT NULL,
    mathematics REAL NOT NULL
)
""")

conn.commit()


# ================= MAIN WINDOW =================

root = tk.Tk()
root.title("Student Grade Management System")
root.geometry("1100x750")
root.configure(bg="#eaf2f8")


# ================= HEADER =================

header = tk.Frame(root, bg="#154360", height=100)
header.pack(fill="x")

tk.Label(
    header,
    text="STUDENT GRADE MANAGEMENT SYSTEM",
    font=("Arial", 24, "bold"),
    bg="#154360",
    fg="white"
).pack(pady=(18, 5))

tk.Label(
    header,
    text="FINAL PROJECT | DAY 10",
    font=("Arial", 11),
    bg="#154360",
    fg="#d6eaf8"
).pack()


# ================= DASHBOARD SUMMARY =================

summary_frame = tk.Frame(root, bg="#eaf2f8")
summary_frame.pack(fill="x", padx=20, pady=15)


def get_student_count():
    cursor.execute("SELECT COUNT(*) FROM students")
    return cursor.fetchone()[0]


def get_marks_count():
    cursor.execute("SELECT COUNT(*) FROM marks")
    return cursor.fetchone()[0]


student_count_var = tk.StringVar()
marks_count_var = tk.StringVar()


def refresh_dashboard():
    student_count_var.set(f"Total Students: {get_student_count()}")
    marks_count_var.set(f"Marks Records: {get_marks_count()}")


tk.Label(
    summary_frame,
    textvariable=student_count_var,
    font=("Arial", 15, "bold"),
    bg="#d6eaf8",
    fg="#154360",
    width=25,
    pady=15
).grid(row=0, column=0, padx=10)

tk.Label(
    summary_frame,
    textvariable=marks_count_var,
    font=("Arial", 15, "bold"),
    bg="#d5f5e3",
    fg="#196f3d",
    width=25,
    pady=15
).grid(row=0, column=1, padx=10)

refresh_dashboard()


# ================= NOTEBOOK =================

notebook = ttk.Notebook(root)
notebook.pack(fill="both", expand=True, padx=20, pady=10)

student_tab = tk.Frame(notebook, bg="white")
marks_tab = tk.Frame(notebook, bg="white")

notebook.add(student_tab, text=" Student Management ")
notebook.add(marks_tab, text=" Marks & Report Card ")


# =====================================================
# TAB 1 - STUDENT MANAGEMENT
# =====================================================

tk.Label(
    student_tab,
    text="Student Registration & Management",
    font=("Arial", 18, "bold"),
    bg="white",
    fg="#154360"
).pack(pady=15)


student_form = tk.Frame(student_tab, bg="white")
student_form.pack(pady=5)


roll_var = tk.StringVar()
name_var = tk.StringVar()
class_var = tk.StringVar()
section_var = tk.StringVar()
email_var = tk.StringVar()


def create_field(parent, label, variable, row, column):
    tk.Label(
        parent,
        text=label,
        font=("Arial", 11, "bold"),
        bg="white"
    ).grid(row=row, column=column, padx=10, pady=8, sticky="w")

    entry = tk.Entry(
        parent,
        textvariable=variable,
        font=("Arial", 11),
        width=23
    )
    entry.grid(row=row, column=column + 1, padx=10, pady=8)

    return entry


roll_entry = create_field(
    student_form, "Roll Number", roll_var, 0, 0
)

create_field(
    student_form, "Student Name", name_var, 0, 2
)

create_field(
    student_form, "Class", class_var, 1, 0
)

create_field(
    student_form, "Section", section_var, 1, 2
)

create_field(
    student_form, "Email", email_var, 2, 0
)


# -------- STUDENT FUNCTIONS --------

def clear_student_form():
    roll_var.set("")
    name_var.set("")
    class_var.set("")
    section_var.set("")
    email_var.set("")


def load_students():
    for item in student_tree.get_children():
        student_tree.delete(item)

    cursor.execute("""
        SELECT roll_no, name, class_name, section, email
        FROM students
        ORDER BY roll_no
    """)

    for row in cursor.fetchall():
        student_tree.insert("", "end", values=row)

    refresh_dashboard()


def add_student():
    roll = roll_var.get().strip()
    name = name_var.get().strip()
    class_name = class_var.get().strip()
    section = section_var.get().strip()
    email = email_var.get().strip()

    if not all([roll, name, class_name, section, email]):
        messagebox.showwarning(
            "Warning",
            "Please fill all fields!"
        )
        return

    try:
        cursor.execute("""
            INSERT INTO students
            (roll_no, name, class_name, section, email)
            VALUES (?, ?, ?, ?, ?)
        """, (roll, name, class_name, section, email))

        conn.commit()

        messagebox.showinfo(
            "Success",
            "Student added successfully!"
        )

        clear_student_form()
        load_students()

    except sqlite3.IntegrityError:
        messagebox.showerror(
            "Error",
            "Roll Number already exists!"
        )


def search_student():
    roll = roll_var.get().strip()

    if not roll:
        messagebox.showwarning(
            "Warning",
            "Enter Roll Number!"
        )
        return

    cursor.execute("""
        SELECT roll_no, name, class_name, section, email
        FROM students
        WHERE roll_no = ?
    """, (roll,))

    row = cursor.fetchone()

    if row:
        roll_var.set(row[0])
        name_var.set(row[1])
        class_var.set(row[2])
        section_var.set(row[3])
        email_var.set(row[4])

        messagebox.showinfo(
            "Found",
            "Student record found!"
        )
    else:
        messagebox.showerror(
            "Error",
            "Student not found!"
        )


def update_student():
    roll = roll_var.get().strip()
    name = name_var.get().strip()
    class_name = class_var.get().strip()
    section = section_var.get().strip()
    email = email_var.get().strip()

    if not all([roll, name, class_name, section, email]):
        messagebox.showwarning(
            "Warning",
            "Please fill all fields!"
        )
        return

    cursor.execute("""
        UPDATE students
        SET name = ?, class_name = ?, section = ?, email = ?
        WHERE roll_no = ?
    """, (name, class_name, section, email, roll))

    conn.commit()

    if cursor.rowcount > 0:
        messagebox.showinfo(
            "Success",
            "Student updated successfully!"
        )
        load_students()
    else:
        messagebox.showerror(
            "Error",
            "Student not found!"
        )


def delete_student():
    roll = roll_var.get().strip()

    if not roll:
        messagebox.showwarning(
            "Warning",
            "Enter Roll Number!"
        )
        return

    confirm = messagebox.askyesno(
        "Confirm Delete",
        f"Delete student {roll}?"
    )

    if confirm:
        cursor.execute(
            "DELETE FROM students WHERE roll_no = ?",
            (roll,)
        )

        # Remove corresponding marks also
        cursor.execute(
            "DELETE FROM marks WHERE roll_no = ?",
            (roll,)
        )

        conn.commit()

        if cursor.rowcount >= 0:
            messagebox.showinfo(
                "Success",
                "Student deleted!"
            )
            clear_student_form()
            load_students()
            load_marks_records()


# -------- STUDENT BUTTONS --------

student_buttons = tk.Frame(student_tab, bg="white")
student_buttons.pack(pady=10)

tk.Button(
    student_buttons,
    text="Add Student",
    bg="#27ae60",
    fg="white",
    font=("Arial", 10, "bold"),
    width=15,
    command=add_student
).grid(row=0, column=0, padx=5)

tk.Button(
    student_buttons,
    text="Search",
    bg="#3498db",
    fg="white",
    font=("Arial", 10, "bold"),
    width=12,
    command=search_student
).grid(row=0, column=1, padx=5)

tk.Button(
    student_buttons,
    text="Update",
    bg="#f39c12",
    fg="white",
    font=("Arial", 10, "bold"),
    width=12,
    command=update_student
).grid(row=0, column=2, padx=5)

tk.Button(
    student_buttons,
    text="Delete",
    bg="#e74c3c",
    fg="white",
    font=("Arial", 10, "bold"),
    width=12,
    command=delete_student
).grid(row=0, column=3, padx=5)

tk.Button(
    student_buttons,
    text="Clear",
    bg="#7f8c8d",
    fg="white",
    font=("Arial", 10, "bold"),
    width=12,
    command=clear_student_form
).grid(row=0, column=4, padx=5)

tk.Button(
    student_buttons,
    text="Refresh",
    bg="#8e44ad",
    fg="white",
    font=("Arial", 10, "bold"),
    width=12,
    command=load_students
).grid(row=0, column=5, padx=5)


# -------- STUDENT TABLE --------

student_table_frame = tk.Frame(student_tab)
student_table_frame.pack(fill="both", expand=True, padx=15, pady=10)

student_columns = (
    "Roll No", "Name", "Class", "Section", "Email"
)

student_tree = ttk.Treeview(
    student_table_frame,
    columns=student_columns,
    show="headings",
    height=8
)

for col in student_columns:
    student_tree.heading(col, text=col)
    student_tree.column(col, width=150, anchor="center")

student_tree.pack(fill="both", expand=True)


def select_student(event):
    selected = student_tree.focus()

    if selected:
        values = student_tree.item(selected, "values")

        roll_var.set(values[0])
        name_var.set(values[1])
        class_var.set(values[2])
        section_var.set(values[3])
        email_var.set(values[4])


student_tree.bind("<<TreeviewSelect>>", select_student)


# =====================================================
# TAB 2 - MARKS & REPORT CARD
# =====================================================

tk.Label(
    marks_tab,
    text="Marks Entry & Report Card",
    font=("Arial", 18, "bold"),
    bg="white",
    fg="#154360"
).pack(pady=15)


marks_form = tk.Frame(marks_tab, bg="white")
marks_form.pack(pady=10)


marks_roll_var = tk.StringVar()
python_var = tk.StringVar()
dbms_var = tk.StringVar()
math_var = tk.StringVar()


create_field(
    marks_form, "Roll Number", marks_roll_var, 0, 0
)

create_field(
    marks_form, "Python Marks", python_var, 1, 0
)

create_field(
    marks_form, "DBMS Marks", dbms_var, 1, 2
)

create_field(
    marks_form, "Math Marks", math_var, 2, 0
)


# -------- MARKS FUNCTIONS --------

def search_marks_student():
    roll = marks_roll_var.get().strip()

    if not roll:
        messagebox.showwarning(
            "Warning",
            "Enter Roll Number!"
        )
        return

    cursor.execute("""
        SELECT roll_no FROM students
        WHERE roll_no = ?
    """, (roll,))

    student = cursor.fetchone()

    if not student:
        messagebox.showerror(
            "Error",
            "Student not found! Add student first."
        )
        return

    cursor.execute("""
        SELECT python, dbms, mathematics
        FROM marks
        WHERE roll_no = ?
    """, (roll,))

    marks = cursor.fetchone()

    if marks:
        python_var.set(marks[0])
        dbms_var.set(marks[1])
        math_var.set(marks[2])
    else:
        python_var.set("")
        dbms_var.set("")
        math_var.set("")

    messagebox.showinfo(
        "Success",
        "Student selected. Enter or update marks."
    )


def save_marks():
    roll = marks_roll_var.get().strip()

    if not roll:
        messagebox.showwarning(
            "Warning",
            "Enter Roll Number first!"
        )
        return

    cursor.execute(
        "SELECT roll_no FROM students WHERE roll_no = ?",
        (roll,)
    )

    if not cursor.fetchone():
        messagebox.showerror(
            "Error",
            "Student not found! Register student first."
        )
        return

    try:
        m1 = float(python_var.get())
        m2 = float(dbms_var.get())
        m3 = float(math_var.get())

    except ValueError:
        messagebox.showerror(
            "Error",
            "Enter valid marks in all subjects!"
        )
        return

    if not all(0 <= m <= 100 for m in (m1, m2, m3)):
        messagebox.showerror(
            "Error",
            "Marks must be between 0 and 100!"
        )
        return

    cursor.execute("""
        INSERT INTO marks (roll_no, python, dbms, mathematics)
        VALUES (?, ?, ?, ?)
        ON CONFLICT(roll_no) DO UPDATE SET
        python = excluded.python,
        dbms = excluded.dbms,
        mathematics = excluded.mathematics
    """, (roll, m1, m2, m3))

    conn.commit()

    messagebox.showinfo(
        "Success",
        "Marks saved successfully!"
    )

    load_marks_records()
    refresh_dashboard()


def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "F"


def generate_report():
    roll = marks_roll_var.get().strip()

    if not roll:
        messagebox.showwarning(
            "Warning",
            "Enter Roll Number!"
        )
        return

    cursor.execute("""
        SELECT roll_no, name, class_name, section
        FROM students
        WHERE roll_no = ?
    """, (roll,))

    student = cursor.fetchone()

    if not student:
        messagebox.showerror(
            "Error",
            "Student not found!"
        )
        return

    cursor.execute("""
        SELECT python, dbms, mathematics
        FROM marks
        WHERE roll_no = ?
    """, (roll,))

    marks = cursor.fetchone()

    if not marks:
        messagebox.showwarning(
            "Warning",
            "Marks not entered yet!"
        )
        return

    m1, m2, m3 = marks

    total = m1 + m2 + m3
    percentage = total / 3
    grade = calculate_grade(percentage)

    status = "PASS" if all(m >= 33 for m in marks) else "FAIL"

    report = tk.Toplevel(root)
    report.title("Student Report Card")
    report.geometry("500x550")
    report.configure(bg="white")

    tk.Label(
        report,
        text="STUDENT REPORT CARD",
        font=("Arial", 20, "bold"),
        bg="white",
        fg="#154360"
    ).pack(pady=15)

    report_text = f"""
================================
       STUDENT REPORT
================================

Roll Number : {student[0]}
Name       : {student[1]}
Class      : {student[2]}
Section     : {student[3]}

--------------------------------
Subject          Marks
--------------------------------
Python           {m1}
DBMS             {m2}
Mathematics      {m3}
--------------------------------

Total            {total} / 300
Percentage        {percentage:.2f}%
Grade            {grade}
Result            {status}

================================
"""

    text_box = tk.Text(
        report,
        font=("Consolas", 12),
        bg="#f4f6f7",
        height=24,
        width=45
    )

    text_box.pack(padx=20, pady=10)
    text_box.insert("1.0", report_text)
    text_box.config(state="disabled")


def clear_marks():
    marks_roll_var.set("")
    python_var.set("")
    dbms_var.set("")
    math_var.set("")


def load_marks_records():
    for item in marks_tree.get_children():
        marks_tree.delete(item)

    cursor.execute("""
        SELECT marks.roll_no, students.name,
               marks.python, marks.dbms, marks.mathematics
        FROM marks
        LEFT JOIN students
        ON marks.roll_no = students.roll_no
        ORDER BY marks.roll_no
    """)

    for row in cursor.fetchall():
        marks_tree.insert("", "end", values=row)


# -------- MARKS BUTTONS --------

marks_buttons = tk.Frame(marks_tab, bg="white")
marks_buttons.pack(pady=10)

tk.Button(
    marks_buttons,
    text="Search Student",
    bg="#3498db",
    fg="white",
    font=("Arial", 10, "bold"),
    width=15,
    command=search_marks_student
).grid(row=0, column=0, padx=7)

tk.Button(
    marks_buttons,
    text="Save Marks",
    bg="#27ae60",
    fg="white",
    font=("Arial", 10, "bold"),
    width=15,
    command=save_marks
).grid(row=0, column=1, padx=7)

tk.Button(
    marks_buttons,
    text="Generate Report",
    bg="#8e44ad",
    fg="white",
    font=("Arial", 10, "bold"),
    width=15,
    command=generate_report
).grid(row=0, column=2, padx=7)

tk.Button(
    marks_buttons,
    text="Clear",
    bg="#7f8c8d",
    fg="white",
    font=("Arial", 10, "bold"),
    width=12,
    command=clear_marks
).grid(row=0, column=3, padx=7)


# -------- MARKS TABLE --------

marks_table_frame = tk.Frame(marks_tab)
marks_table_frame.pack(fill="both", expand=True, padx=15, pady=10)

marks_columns = (
    "Roll No", "Name", "Python", "DBMS", "Mathematics"
)

marks_tree = ttk.Treeview(
    marks_table_frame,
    columns=marks_columns,
    show="headings",
    height=8
)

for col in marks_columns:
    marks_tree.heading(col, text=col)
    marks_tree.column(col, width=150, anchor="center")

marks_tree.pack(fill="both", expand=True)


def select_marks_record(event):
    selected = marks_tree.focus()

    if selected:
        values = marks_tree.item(selected, "values")

        marks_roll_var.set(values[0])
        python_var.set(values[2])
        dbms_var.set(values[3])
        math_var.set(values[4])


marks_tree.bind("<<TreeviewSelect>>", select_marks_record)


# ================= FOOTER =================

tk.Label(
    root,
    text="Python | Tkinter | SQLite | Final Project",
    font=("Arial", 10),
    bg="#eaf2f8",
    fg="#566573"
).pack(pady=8)


# ================= LOAD DATA =================

load_students()
load_marks_records()


# ================= RUN APPLICATION =================

root.mainloop()

conn.close()