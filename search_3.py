def search_student(students):
    """Searches for a student using the student ID."""
    print("\n--- Search Student ---")
    student_id = input("Enter Student ID to search: ").strip()
    student = students.get(student_id)

    if student:
        print("\nStudent Found:")
        print(f"  ID:         {student_id}")
        print(f"  Name:       {student['name']}")
        print(f"  Department: {student['department']}")
        print(f"  Year:       {student['year']}")
    else:
        print(f"No student found with ID '{student_id}'.")