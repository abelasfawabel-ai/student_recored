from display_2 import display_all_students
from modify_4 import delete_student, update_student
from search_3 import search_student
from storage_5 import get_valid_year, load_students, save_students


def register_student(students):
    """Registers a new student using ID, name, department, and year of study."""
    print("\n--- Register New Student ---")
    student_id = input("Enter Student ID: ").strip()

    if not student_id:
        print("Student ID cannot be empty.")
        return
    if student_id in students:
        print(f"A student with ID '{student_id}' already exists.")
        return

    name = input("Enter Full Name: ").strip()
    department = input("Enter Department: ").strip()
    if not name or not department:
        print("Name and department cannot be empty.")
        return

    year = get_valid_year()

    students[student_id] = {
        "name": name,
        "department": department,
        "year": year,
    }
    save_students(students)
    print(f"Success: Student '{name}' (ID: {student_id}) registered.")


def main():
    students = load_students()

    while True:
        print("\n=========================================")
        print("  STUDENT RECORD MANAGEMENT SYSTEM")
        print("=========================================")
        print("1. Register New Student")
        print("2. Display All Students")
        print("3. Search Student by ID")
        print("4. Update Student Record")
        print("5. Delete Student Record")
        print("6. Exit")

        choice = input("Select an option (1-6): ").strip()

        if choice == "1":
            register_student(students)
        elif choice == "2":
            display_all_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            update_student(students)
        elif choice == "5":
            delete_student(students)
        elif choice == "6":
            save_students(students)
            print("Records saved to students.txt. Goodbye!")
            break
        else:
            print("Invalid choice. Enter 1 to 6.")


if __name__ == "__main__":
    main()