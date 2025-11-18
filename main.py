import json
import os
#
from grades.grade_calculator_00 import (
    calculate_grades,
    compute_class_analytics
)

from modules_store.registry import (
    search_student,
    add_student,
    remove_student,
    add_assignment_column,
    remove_assignment_column,
    add_cat_column,
    remove_cat_column,
    add_exam_column,
    remove_exam_column,
    add_group_cat,
    remove_group_cat,
    add_group_project,
    remove_group_project,
    print_student_report,
    remove_column_by_name
)

DATA_PATH = "data/registry.json"


def load_data():
    if not os.path.exists(DATA_PATH):
        print(f"❌ Data file not found at {DATA_PATH}")
        return []
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def save_data(data):
    with open(DATA_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
    print("✅ Data successfully saved!")


def main():
    print("\n🎓 STUDENT REGISTRY SYSTEM")
    print("=" * 40)

    while True:
        print("""
        Please choose an action:
        1. Search / Edit student
        2. Add student
        3. Remove student
        4. Add assignment column
        5. Remove assignment column
        6. Add CAT column
        7. Remove CAT column
        8. Add Exam column
        9. Remove Exam column
        10. Add Group CAT column
        11. Remove Group CAT column
        12. Add Group Project column
        13. Remove Group Project column
        14. Print student report
        15. remove column/category by name
        16. Compute and display grades
        17. compute class analytics [currently inactive]
        0. Exit
        """)

        choice = input("Enter choice (0–17): ").strip()

        data = load_data()

        if choice == "1":
            search_student(data,DATA_PATH)
        elif choice == "2":
            add_student(data,DATA_PATH)
            #save_data(data)
        elif choice == "3":
            remove_student(data,DATA_PATH)
            save_data(data)
        elif choice == "4":
            add_assignment_column(data,DATA_PATH)
            save_data(data)
        elif choice == "5":
            remove_assignment_column(data,DATA_PATH)
            save_data(data)
        elif choice == "6":
            add_cat_column(data,DATA_PATH)
            save_data(data)
        elif choice == "7":
            remove_cat_column(data,DATA_PATH)
            save_data(data)
        elif choice == "8":
            add_exam_column(data,DATA_PATH)
            save_data(data)
        elif choice == "9":
            remove_exam_column(data,DATA_PATH)
            save_data(data)
        elif choice == "10":
            add_group_cat(data,DATA_PATH)
            save_data(data)
        elif choice == "11":
            remove_group_cat(data,DATA_PATH)
            save_data(data)
        elif choice == "12":
            add_group_project(data,DATA_PATH)
            save_data(data)
        elif choice == "13":
            remove_group_project(data,DATA_PATH)
            save_data(data)
        elif choice == "14":
            print_student_report(data,DATA_PATH)
        elif choice == "15":
            remove_column_by_name(data, DATA_PATH)
        elif choice == "16":
            calculate_grades()
        elif choice == "17":
            compute_class_analytics()
        elif choice == "0":
            print("👋 Exiting program...")
            break
        else:
            print("⚠️ Invalid option, please try again.")


if __name__ == "__main__":
    main()
