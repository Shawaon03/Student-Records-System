import os
from student import Student

FILE_NAME = "students.csv"


def load_students():
    students = []
    if not os.path.exists(FILE_NAME):
        return students

    with open(FILE_NAME, "r") as file:
        for line in file:
            data = line.strip().split(",")
            if len(data) == 4:
                name, roll, email, dept = data
                students.append(Student(name, int(roll), email, dept))
    return students


def save_students(students):
    with open(FILE_NAME, "w") as file:
        for student in students:
            file.write(",".join(student.to_list()) + "\n")
