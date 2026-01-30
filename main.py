from file_handler import load_students
from operations import add_student, view_students, search_student, remove_student


def menu():
    print("\n=========== MENU ===========")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Remove Student")
    print("5. Exit")
    print("============================")


def main():
    print("Welcome to the Student Record Management System!")
    print("Loading student records from students.csv... ", end="")
    students = load_students()
    print("Done!")

    while True:
        menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            add_student(students)
        elif choice == "2":
            view_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            remove_student(students)
        elif choice == "5":
            print("Thank you for using the Student Record Management System. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
