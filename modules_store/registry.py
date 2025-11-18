import re
import json
from grades.grade_calculator import calculate_student_grade

# ============ UTILITY HELPERS ============

def _find_student(data, query):
    """Helper: find a student by name, email, or ID (case-insensitive, tolerant to None)."""
    query = query.lower().strip()
    matches = []
    for student in data:
        name = str(student.get("name") or "").lower()
        email = str(student.get("email") or "").lower()
        sid = str(student.get("school_id") or "").lower()
        if query in name or query in email or query in sid:
            matches.append(student)
    return matches


def _validate_email(email):
    """Helper: check email format (only if not empty)."""
    if not email:  # allow empty emails
        return True
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    return bool(re.match(pattern, email))


def _save_data(data, json_path):
    """Write updated data to JSON file."""
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)
    print("💾 Changes saved successfully!\n")
    print(f"📝 Saving to file: {json_path}")
    return data


# ============ CORE FUNCTIONS ============

def search_student(data, json_path):
    """Search for a student, then choose to edit or calculate their grade."""
    query = input("🔍 Enter name, email, or school ID to search: ").strip()
    matches = _find_student(data, query)

    if not matches:
        print("❌ No matching student found.")
        return data

    # Display matches
    print("\n🎯 Found the following student(s):")
    for i, student in enumerate(matches, start=1):
        print(f"\n[{i}] ------------------------------")
        for key, value in student.items():
            print(f"{key:15}: {value}")

    # Select student
    while True:
        try:
            choice = int(input("\nSelect student number (or 0 to cancel): "))
            if choice == 0:
                return data
            if 1 <= choice <= len(matches):
                selected = matches[choice - 1]
                break
            else:
                print("❌ Invalid selection. Try again.")
        except ValueError:
            print("⚠️ Enter a valid number.")

    # Action menu for the selected student
    while True:
        print("\n🧭 What would you like to do?")
        print("1. Edit student details")
        print("2. Calculate student grade")
        print("0. Go back")

        sub_choice = input("Enter your choice: ").strip()

        if sub_choice == "1":
            _edit_student(selected, data, json_path)
            return data  # Data is saved within _edit_student
        elif sub_choice == "2":
            calculate_student_grade(selected)
        elif sub_choice == "0":
            return data
        else:
            print("⚠️ Invalid option. Please try again.")


def _edit_student(selected, data, json_path):
    """Helper: edit a student's record and save changes."""
    print("\n📝 Edit Mode:")
    keys = list(selected.keys())
    for i, key in enumerate(keys, start=1):
        print(f"[{i}] {key}: {selected[key]}")

    while True:
        try:
            field_choice = int(input("\nEnter number of the field to edit (0 to cancel): "))
            if field_choice == 0:
                print("↩️  Edit cancelled.")
                return
            if 1 <= field_choice <= len(keys):
                field = keys[field_choice - 1]
                new_value = input(f"Enter new value for '{field}': ").strip()

                # Optional: handle numeric conversions
                if new_value.replace(".", "", 1).isdigit():
                    new_value = float(new_value) if "." in new_value else int(new_value)

                selected[field] = new_value
                print(f"✅ Updated '{field}' to '{new_value}'")
                _save_data(data, json_path)
                return
            else:
                print("❌ Invalid number.")
        except ValueError:
            print("⚠️ Please enter a valid number.")



def add_student(data, json_path):
    print("\n➕ Adding a new student")
    name = input("Enter full name: ").strip()
    email = input("Enter email (press Enter to skip): ").strip()
    school_id = input("Enter school ID (press Enter to skip): ").strip()

    # Name is required, others optional
    if not name:
        print("⚠️ Name is required.")
        return data

    # If email is provided, validate it
    if email and not _validate_email(email):
        print("❌ Invalid email format.")
        return data

    # Normalize missing values
    email = email if email else None
    school_id = school_id if school_id else None

    # Prevent duplicates (ignore None)
    for s in data:
        existing_email = (s.get("email") or "").lower()
        existing_id = (s.get("school_id") or "")
        if email and email.lower() == existing_email:
            print("⚠️ Student with this email already exists.")
            return data
        if school_id and school_id == existing_id:
            print("⚠️ Student with this ID already exists.")
            return data

    # Create student entry
    new_student = {"name": name, "email": email, "school_id": school_id}

    # Initialize with defaults for existing score columns
    if data:  # only if data not empty
        for key in data[0].keys():
            if key not in new_student and key not in ["name", "email", "school_id"]:
                new_student[key] = 0

    data.append(new_student)
    print(f"✅ Student '{name}' added successfully.")

    return _save_data(data, json_path)


def remove_student(data, json_path):
    query = input("🗑️ Enter name, email, or school ID of student to remove: ").strip()
    matches = _find_student(data, query)

    if not matches:
        print("❌ No matching student found.")
        return data

    if len(matches) == 1:
        data.remove(matches[0])
        print(f"✅ Removed {matches[0]['name']}.")
    else:
        print("\nMultiple matches found:")
        for i, s in enumerate(matches, 1):
            print(f"[{i}] {s['name']} ({s['email']})")
        choice = input("Enter number to remove: ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(matches):
            data.remove(matches[int(choice) - 1])
            print("✅ Student removed.")
        else:
            print("⚠️ Invalid choice.")

    return _save_data(data, json_path)


# ======== COLUMN MANAGEMENT FUNCTIONS ========

def _add_column(data, col_name):
    if not data:
        print("⚠️ No data found.")
        return False
    if col_name in data[0]:
        print(f"⚠️ Column '{col_name}' already exists.")
        return False
    for student in data:
        student[col_name] = 0
    print(f"✅ Added new column: {col_name}")
    return True


def _remove_column(data, col_name):
    if not data:
        print("⚠️ No data found.")
        return False
    if col_name not in data[0]:
        print(f"⚠️ Column '{col_name}' not found.")
        return False
    for student in data:
        student.pop(col_name, None)
    print(f"✅ Removed column: {col_name}")
    return True


def add_assignment_column(data, json_path):
    num = input("Enter assignment number (e.g., 4): ").strip()
    if num.isdigit() and _add_column(data, f"assignment_{num}"):
        return _save_data(data, json_path)
    print("⚠️ Invalid number.")
    return data


def remove_assignment_column(data, json_path):
    num = input("Enter assignment number to remove (e.g., 3): ").strip()
    if num.isdigit() and _remove_column(data, f"assignment_{num}"):
        return _save_data(data, json_path)
    print("⚠️ Invalid number.")
    return data


def add_cat_column(data, json_path):
    num = input("Enter CAT number (e.g., 1 or 2): ").strip()
    if num.isdigit() and _add_column(data, f"cat_{num}"):
        return _save_data(data, json_path)
    print("⚠️ Invalid number.")
    return data


def remove_cat_column(data, json_path):
    num = input("Enter CAT number to remove (e.g., 1): ").strip()
    if num.isdigit() and _remove_column(data, f"cat_{num}"):
        return _save_data(data, json_path)
    print("⚠️ Invalid number.")
    return data


def add_exam_column(data, json_path):
    name = input("Enter exam name (e.g., 'main_exam', 'final_exam'): ").strip()
    if _add_column(data, name):
        return _save_data(data, json_path)
    return data


def remove_exam_column(data, json_path):
    name = input("Enter exam name to remove: ").strip()
    if _remove_column(data, name):
        return _save_data(data, json_path)
    return data


def add_group_cat(data, json_path):
    num = input("Enter Group CAT number (e.g., 1, 2): ").strip()
    if num.isdigit():
        _add_column(data, f"group_cat_{num}")
        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)
        print("💾 Changes saved successfully!")
    else:
        print("⚠️ Invalid number.")


def remove_group_cat(data, json_path):
    num = input("Enter Group CAT number to remove (e.g., 1): ").strip()
    if num.isdigit():
        _remove_column(data, f"group_cat_{num}")
        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)
        print("💾 Changes saved successfully!")
    else:
        print("⚠️ Invalid number.")


def add_group_project(data, json_path):
    name = input("Enter Group Project name or number (e.g., '1' or 'final'): ").strip()
    if name:
        _add_column(data, f"group_project_{name}")
        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)
        print("💾 Changes saved successfully!")
    else:
        print("⚠️ Invalid input.")


def remove_group_project(data, json_path):
    name = input("Enter Group Project name or number to remove: ").strip()
    if name:
        _remove_column(data, f"group_project_{name}")
        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)
        print("💾 Changes saved successfully!")
    else:
        print("⚠️ Invalid input.")

def remove_column_by_name(data, json_path):
    """Removes a column explicitly by its name from the registry."""
    if not data:
        print("⚠️ No data found.")
        return

    # Show available columns first
    print("\n📋 Available columns:")
    for key in data[0].keys():
        print("-", key)

    col_name = input("\nEnter the exact column name to remove: ").strip()

    # Case-insensitive match check
    keys_lower = {k.lower(): k for k in data[0].keys()}
    if col_name.lower() not in keys_lower:
        print(f"❌ Column '{col_name}' not found in registry.")
        return

    actual_name = keys_lower[col_name.lower()]
    confirm = input(f"⚠️ Are you sure you want to remove '{actual_name}'? (y/n): ").strip().lower()

    if confirm != "y":
        print("❎ Operation cancelled.")
        return

    for student in data:
        student.pop(actual_name, None)

    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)
    print(f"✅ Column '{actual_name}' removed and registry updated.")



# ======== REPORT GENERATION ========

def print_student_report(data, json_path):
    query = input("📄 Enter name, email, or school ID to print report: ").strip()
    matches = _find_student(data, query)

    if not matches:
        print("❌ No matching student found.")
        return data

    student = matches[0]
    print("\n🎓 Student Report")
    print("=" * 40)
    for key, value in student.items():
        print(f"{key:20}: {value}")
    print("=" * 40)
    return data
