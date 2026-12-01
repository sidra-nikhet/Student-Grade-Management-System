import tkinter as tk
from tkinter import messagebox

# Main Window
root = tk.Tk()
root.title("Student Registration")
root.geometry("700x600")
root.configure(bg="#F2F5FA")
root.resizable(False, False)

# Heading
title = tk.Label(
    root,
    text="STUDENT REGISTRATION FORM",
    font=("Arial", 22, "bold"),
    bg="#F2F5FA",
    fg="#1E3A5F"
)
title.pack(pady=20)

# Form Frame
form_frame = tk.Frame(root, bg="white", padx=30, pady=25)
form_frame.pack(pady=10)

# Labels and Entries
labels = ["Student Name", "Roll Number", "Class", "Section", "Email"]

entries = {}

for i, label_text in enumerate(labels):
    label = tk.Label(
        form_frame,
        text=label_text,
        font=("Arial", 12),
        bg="white",
        width=15,
        anchor="w"
    )
    label.grid(row=i, column=0, pady=10)

    entry = tk.Entry(form_frame, font=("Arial", 12), width=30)
    entry.grid(row=i, column=1, pady=10)

    entries[label_text] = entry

# Gender Selection
gender_label = tk.Label(
    form_frame,
    text="Gender",
    font=("Arial", 12),
    bg="white",
    width=15,
    anchor="w"
)
gender_label.grid(row=5, column=0, pady=10)

gender_var = tk.StringVar(value="Male")

gender_frame = tk.Frame(form_frame, bg="white")
gender_frame.grid(row=5, column=1, sticky="w")

tk.Radiobutton(
    gender_frame,
    text="Male",
    variable=gender_var,
    value="Male",
    bg="white"
).pack(side="left")

tk.Radiobutton(
    gender_frame,
    text="Female",
    variable=gender_var,
    value="Female",
    bg="white"
).pack(side="left")

tk.Radiobutton(
    gender_frame,
    text="Other",
    variable=gender_var,
    value="Other",
    bg="white"
).pack(side="left")

# Submit Function
def submit_form():
    data = {}

    for label in labels:
        value = entries[label].get().strip()

        if value == "":
            messagebox.showwarning("Warning", f"Please enter {label}")
            return

        data[label] = value

    data["Gender"] = gender_var.get()

    messagebox.showinfo(
        "Registration Successful",
        f"Student Registered Successfully!\n\n"
        f"Name: {data['Student Name']}\n"
        f"Roll Number: {data['Roll Number']}\n"
        f"Class: {data['Class']}\n"
        f"Section: {data['Section']}\n"
        f"Email: {data['Email']}\n"
        f"Gender: {data['Gender']}"
    )

# Clear Function
def clear_form():
    for entry in entries.values():
        entry.delete(0, tk.END)

    gender_var.set("Male")

# Back Function
def go_back():
    root.destroy()

# Buttons Frame
button_frame = tk.Frame(root, bg="#F2F5FA")
button_frame.pack(pady=20)

# Submit Button
tk.Button(
    button_frame,
    text="Submit",
    font=("Arial", 11, "bold"),
    bg="#1E3A5F",
    fg="white",
    width=12,
    command=submit_form,
    cursor="hand2"
).grid(row=0, column=0, padx=10)

# Clear Button
tk.Button(
    button_frame,
    text="Clear",
    font=("Arial", 11, "bold"),
    bg="#E5A000",
    fg="white",
    width=12,
    command=clear_form,
    cursor="hand2"
).grid(row=0, column=1, padx=10)

# Back Button
tk.Button(
    button_frame,
    text="Back",
    font=("Arial", 11, "bold"),
    bg="#C0392B",
    fg="white",
    width=12,
    command=go_back,
    cursor="hand2"
).grid(row=0, column=2, padx=10)

# Footer
tk.Label(
    root,
    text="Day 2 Challenge | Student Registration",
    font=("Arial", 10),
    bg="#F2F5FA",
    fg="#777777"
).pack(side="bottom", pady=10)

# Run Application
root.mainloop()