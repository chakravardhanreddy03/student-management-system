from student import Student
from database import Database

db = Database()

while True:

    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        student_id = int(input("Enter ID: "))
        name = input("Enter Name: ")
        branch = input("Enter Branch: ")
        year = int(input("Enter Year: "))
        cgpa = float(input("Enter CGPA: "))

        student = Student(
            student_id,
            name,
            branch,
            year,
            cgpa
        )

        db.add_student(student)

    elif choice == "2":

        db.view_students()

    elif choice == "3":

        student_id = int(input("Enter Student ID: "))
        db.search_student(student_id)

    elif choice == "4":

        student_id = int(input("Enter Student ID: "))
        new_cgpa = float(input("Enter New CGPA: "))
        new_year = int(input("Enter New Year: "))
        db.update_student(student_id, new_cgpa, new_year)

    elif choice == "5":

        student_id = int(input("Enter Student ID: "))

        db.delete_student(student_id)

    elif choice == "6":

        db.close()
        print("Exiting...")
        break

    else:

        print("Invalid Choice")