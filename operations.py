from student import Student
from file_handler import save_students


def is_duplicate_roll(students, roll):
    for s in students:
        if s.roll == roll:
            return True
    return False


def add_student(students):
    try:
        name = input("Enter Student Name: ").strip()
        if not name.isalpha():
            raise ValueError("Student name must be a string.")

        roll = int(input("Enter Roll Number: "))
        if is_duplicate_roll(students, roll):
            print("Error: Roll number already exists for another student.")
            return

        email = input("Enter Email: ").strip()
        department = input("Enter Department: ").strip()

        student = Student(name, roll, email, department)
        students.append(student)
        save_students(students)
        print("Student record added successfully!")

    except ValueError as e:
        print("Error:", e)


def view_students(students):
    if not students:
        print("No student records found.")
        return

    print("\n===== All Students =====\n")
    for i, s in enumerate(students, start=1):
        print(f"{i}. Name : {s.name}")
        print(f"   Roll : {s.roll}")
        print(f"   Email : {s.email}")
        print(f"   Department : {s.department}\n")
    print("========================")


def search_student(students):
    term = input("Enter search term (name/email/roll): ").lower()
    found = False

    for s in students:
        if (term in s.name.lower()
                or term in s.email.lower()
                or term == str(s.roll)):
            print("\nSearch Result:")
            print(f"Name : {s.name}")
            print(f"Roll : {s.roll}")
            print(f"Email : {s.email}")
            print(f"Department : {s.department}")
            found = True

    if not found:
        print("No matching student found.")


def remove_student(students):
    try:
        roll = int(input("Enter the roll number of the student to delete: "))
        for s in students:
            if s.roll == roll:
                confirm = input(
                    f"Are you sure you want to delete student with roll number {roll}? (yes/no): "
                ).lower()
                if confirm == "yes":
                    students.remove(s)
                    save_students(students)
                    print("Student record deleted successfully!")
                return
        print("Student not found.")

    except ValueError:
        print("Roll number must be an integer.")
