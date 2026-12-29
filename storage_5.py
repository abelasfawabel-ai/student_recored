DATA_FILE = "students.txt"
SEPARATOR = "|"
MIN_YEAR = 1
MAX_YEAR = 7


def is_valid_year(year):
    """Checks whether a year of study is within the valid range."""
    return MIN_YEAR <= year <= MAX_YEAR


def get_valid_year():
    """Prompts until a valid integer year of study is entered."""
    while True:
        try:
            year = int(input(f"Enter year of study ({MIN_YEAR}-{MAX_YEAR}): ").strip())
            if is_valid_year(year):
                return year
            print(f"Please enter a number between {MIN_YEAR} and {MAX_YEAR}.")
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def load_students():
    """Loads student records from students.txt when the program starts."""
    students = {}

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                line = line.strip()
                if not line:
                    continue

                parts = line.split(SEPARATOR)
                if len(parts) != 4:
                    print(f"[Warning] Skipping corrupted line {line_number} in {DATA_FILE}.")
                    continue

                student_id, name, department, year_text = [p.strip() for p in parts]
                try:
                    year = int(year_text)
                except ValueError:
                    print(f"[Warning] Invalid year on line {line_number}; skipping record.")
                    continue

                students[student_id] = {
                    "name": name,
                    "department": department,
                    "year": year,
                }
    except FileNotFoundError:
        return students
    except OSError as e:
        print(f"[Error] Could not read {DATA_FILE}: {e}")

    return students


def save_students(students):
    """Saves all student records to students.txt."""
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            for student_id, info in students.items():
                safe_name = info["name"].replace(SEPARATOR, "/")
                safe_dept = info["department"].replace(SEPARATOR, "/")
                file.write(
                    f"{student_id}{SEPARATOR}{safe_name}{SEPARATOR}{safe_dept}{SEPARATOR}{info['year']}\n"
                )
    except OSError as e:
        print(f"[Error] Could not save {DATA_FILE}: {e}")