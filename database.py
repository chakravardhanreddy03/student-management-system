import sqlite3

class Database:

    def __init__(self):
        self.conn = sqlite3.connect("student.db")
        self.cursor = self.conn.cursor()

    def add_student(self, student):
        try:
            self.cursor.execute(
                 "INSERT INTO students VALUES (?, ?, ?, ?, ?)",
                 (
                     student.student_id,
                     student.name,
                     student.branch,
                     student.year,
                     student.cgpa
                 )
             )

            self.conn.commit()
            print("Student Added Successfully")
        except sqlite3.IntegrityError:
            print("Student ID already exists")

    def view_students(self):    
        self.cursor.execute("SELECT * FROM students")

        students = self.cursor.fetchall()
        for student in students:
            print(student)
    def search_student(self, student_id):
        self.cursor.execute("SELECT * FROM students WHERE id = ?", (student_id,))
        student = self.cursor.fetchone()
        if student:
            print(student)
        else:
            print("student not found")
    def update_student(self, student_id, new_cgpa, new_year):
        self.cursor.execute("UPDATE students SET cgpa = ?, year = ? WHERE id = ?", (new_cgpa, new_year, student_id))
        self.conn.commit()
        if self.cursor.rowcount > 0:
            print("student updated sucessfully")
        else:
            print("student not found")
    def delete_student(self, student_id):
        self.cursor.execute("DELETE FROM students WHERE id = ?", (student_id,))
        self.conn.commit()
        if self.cursor.rowcount > 0:
            print("student deleted succesfully")
        else:
            print("student not found")           
    def close(self):
        self.conn.close()
        