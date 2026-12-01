import tkinter as tk
from tkinter import messagebox

# Main Window
root = tk.Tk()
root.title("Student Grade Management System")
root.geometry("900x600")
root.configure(bg="#F2F5FA")
root.resizable(False, False)

# Heading
title = tk.Label(
    root,
    text="STUDENT GRADE MANAGEMENT SYSTEM",
    font=("Arial", 22, "bold"),
    bg="#F2F5FA",
    fg="#1E3A5F"
)
title.pack(pady=30)

# Subtitle
subtitle = tk.Label(
    root,
    text="Manage Student Records, Marks & Grades",
    font=("Arial", 12),
    bg="#F2F5FA",
    fg="#555555"
)
subtitle.pack(pady=5)

# Button Frame
button_frame = tk.Frame(root, bg="#F2F5FA")
button_frame.pack(pady=40)

# Button Style
button_style = {
    "font": ("Arial", 12, "bold"),
    "width": 22,
    "height": 2,
    "bg": "#1E3A5F",
    "fg": "white",
    "activebackground": "#345D8A",
    "activeforeground": "white",
    "cursor": "hand2"
}

# Buttons
btn1 = tk.Button(button_frame, text="Student Registration", **button_style)
btn1.grid(row=0, column=0, padx=20, pady=15)

btn2 = tk.Button(button_frame, text="Marks Entry", **button_style)
btn2.grid(row=0, column=1, padx=20, pady=15)

btn3 = tk.Button(button_frame, text="Grade Calculation", **button_style)
btn3.grid(row=1, column=0, padx=20, pady=15)

btn4 = tk.Button(button_frame, text="Student Records", **button_style)
btn4.grid(row=1, column=1, padx=20, pady=15)

# Exit Function
def exit_app():
    answer = messagebox.askyesno(
        "Exit",
        "Are you sure you want to exit?"
    )
    if answer:
        root.destroy()

# Exit Button
exit_button = tk.Button(
    root,
    text="Exit Application",
    font=("Arial", 11, "bold"),
    width=18,
    bg="#C0392B",
    fg="white",
    cursor="hand2",
    command=exit_app
)
exit_button.pack(pady=25)

# Footer
footer = tk.Label(
    root,
    text="Day 1 Challenge | GUI Development with Python",
    font=("Arial", 10),
    bg="#F2F5FA",
    fg="#777777"
)
footer.pack(side="bottom", pady=15)

# Run Application
root.mainloop()