from storage_5 import is_valid_year, save_students


def update_student(students):
    """Updates an existing student's record."""
    print("\n--- Update Student Record ---")
    student_id = input("Enter Student ID to update: ").strip()

    if student_id not in students:
        print(f"No student found with ID '{student_id}'.")
        return

    current = students[student_id]
    print("Leave a field blank to keep the current value.")

    new_name = input(f"New Name [{current['name']}]: ").strip()
    new_dept = input(f"New Department [{current['department']}]: ").strip()
    new_year_input = input(f"New Year [{current['year']}]: ").strip()

    if new_name:
        current["name"] = new_name
    if new_dept:
        current["department"] = new_dept
    if new_year_input:
        try:
            year = int(new_year_input)
            if is_valid_year(year):
                current["year"] = year
            else:
                print("Year must be 1-7. Keeping old year.")
        except ValueError:
            print("Invalid year. Keeping old year.")

    save_students(students)
    print(f"Success: Record '{student_id}' updated.")


def delete_student(students):
    """Deletes a student record by Student ID."""
    print("\n--- Delete Student Record ---")
    student_id = input("Enter Student ID to delete: ").strip()

    if student_id not in students:
        print(f"No student found with ID '{student_id}'.")
        return

    confirm = input(f"Delete '{students[student_id]['name']}'? (y/n): ").strip().lower()
    if confirm == "y":
        del students[student_id]
        save_students(students)
        print(f"Success: Student '{student_id}' deleted.")
    else:
        print("Deletion cancelled.")