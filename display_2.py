def display_all_students(students):
    """Displays all registered students in a formatted table."""
    print("\n--- All Registered Students ---")
    if not students:
        print("No student records found.")
        return

    print(f"{'ID':<15} {'Name':<25} {'Department':<25} {'Year':<5}")
    print("-" * 72)
    for student_id, info in students.items():
        print(
            f"{student_id:<15} {info['name']:<25} {info['department']:<25} {info['year']:<5}"
        )