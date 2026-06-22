from student import Student
from database import Database
import tkinter as tk
from tkinter import messagebox

db = Database()

root = tk.Tk()

root.title("Student Management System")
root.geometry("500x400")

title = tk.Label(
    root,
    text="Student Management System",
    font=("Arial", 16)
)
title.pack(pady=10)

# Student ID
tk.Label(root, text="Student ID").pack()
id_entry = tk.Entry(root)
id_entry.pack()

# Name
tk.Label(root, text="Name").pack()
name_entry = tk.Entry(root)
name_entry.pack()

# Branch
tk.Label(root, text="Branch").pack()
branch_entry = tk.Entry(root)
branch_entry.pack()

# Year
tk.Label(root, text="Year").pack()
year_entry = tk.Entry(root)
year_entry.pack()

# CGPA
tk.Label(root, text="CGPA").pack()
cgpa_entry = tk.Entry(root)
cgpa_entry.pack()

def add_student():

    student_id = int(id_entry.get())
    name = name_entry.get()
    branch = branch_entry.get()
    year = int(year_entry.get())
    cgpa = float(cgpa_entry.get())

    student = Student(
        student_id,
        name,
        branch,
        year,
        cgpa
    )

    db.add_student(student)
    id_entry.delete(0, tk.END)
    name_entry.delete(0, tk.END)
    branch_entry.delete(0, tk.END)
    year_entry.delete(0, tk.END)
    cgpa_entry.delete(0, tk.END)
try:
    ...
except ValueError:
    messagebox.showerror(
        "Error",
        "Please enter valid data"
    )
    messagebox.showinfo(
        "Success",
        "Student Added Successfully"
    )
add_button = tk.Button(
    root,
    text="Add Student",
    command=add_student
)

add_button.pack(pady=10)
def view_students():

    db.cursor.execute("SELECT * FROM students")

    students = db.cursor.fetchall()

    result_text.delete("1.0", tk.END)

    for student in students:
        result_text.insert(
            tk.END,
            str(student) + "\n"
        )
view_button = tk.Button(
    root,
    text="View Students",
    command=view_students
)

view_button.pack()
result_text = tk.Text(
    root,
    height=10,
    width=50
)

result_text.pack(pady=10)
root.mainloop()