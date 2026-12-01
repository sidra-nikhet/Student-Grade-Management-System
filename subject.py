import tkinter as tk
from tkinter import ttk, messagebox

# Main Window
root = tk.Tk()
root.title("Subject Management System")
root.geometry("850x600")
root.configure(bg="#F2F5FA")
root.resizable(False, False)

# Heading
title = tk.Label(
    root,
    text="SUBJECT MANAGEMENT SYSTEM",
    font=("Arial", 22, "bold"),
    bg="#F2F5FA",
    fg="#1E3A5F"
)
title.pack(pady=20)

# Form Frame
form_frame = tk.Frame(root, bg="white", padx=25, pady=20)
form_frame.pack(pady=10)

# Labels
labels = ["Subject Name", "Subject Code", "Credits"]
entries = {}

for i, text in enumerate(labels):
    tk.Label(
        form_frame,
        text=text,
        font=("Arial", 12),
        bg="white",
        width=15,
        anchor="w"
    ).grid(row=i, column=0, pady=8)

    entry = tk.Entry(form_frame, font=("Arial", 12), width=30)
    entry.grid(row=i, column=1, pady=8)

    entries[text] = entry

# Table Frame
table_frame = tk.Frame(root, bg="#F2F5FA")
table_frame.pack(pady=15)

# Treeview Table
columns = ("Subject Name", "Subject Code", "Credits")

table = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings",
    height=8
)

for col in columns:
    table.heading(col, text=col)
    table.column(col, width=170, anchor="center")

table.pack()

# Add Subject Function
def add_subject():
    values = []

    for label in labels:
        value = entries[label].get().strip()

        if value == "":
            messagebox.showwarning(
                "Warning",
                f"Please enter {label}"
            )
            return

        values.append(value)

    # Check duplicate subject code
    for item in table.get_children():
        existing = table.item(item, "values")

        if existing[1].lower() == values[1].lower():
            messagebox.showerror(
                "Error",
                "Subject Code already exists!"
            )
            return

    table.insert("", tk.END, values=values)

    messagebox.showinfo(
        "Success",
        "Subject added successfully!"
    )

    clear_form()

# Delete Subject Function
def delete_subject():
    selected = table.selection()

    if not selected:
        messagebox.showwarning(
            "Warning",
            "Please select a subject to delete!"
        )
        return

    for item in selected:
        table.delete(item)

    messagebox.showinfo(
        "Success",
        "Subject deleted successfully!"
    )

# Clear Function
def clear_form():
    for entry in entries.values():
        entry.delete(0, tk.END)

# Button Frame
button_frame = tk.Frame(root, bg="#F2F5FA")
button_frame.pack(pady=15)

# Add Button
tk.Button(
    button_frame,
    text="Add Subject",
    font=("Arial", 11, "bold"),
    bg="#1E3A5F",
    fg="white",
    width=15,
    command=add_subject
).grid(row=0, column=0, padx=10)

# Delete Button
tk.Button(
    button_frame,
    text="Delete Subject",
    font=("Arial", 11, "bold"),
    bg="#C0392B",
    fg="white",
    width=15,
    command=delete_subject
).grid(row=0, column=1, padx=10)

# Clear Button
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
    text="Day 3 Challenge | Subject Management",
    font=("Arial", 10),
    bg="#F2F5FA",
    fg="#777777"
).pack(side="bottom", pady=10)

# Run Application
root.mainloop()