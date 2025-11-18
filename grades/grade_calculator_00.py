"""
grade_calculator.py

Unified grade computation and analytics tool.

Reads JSON data from data/registry.json and computes:
 - Per-student weighted grades and section letter grades
 - Class-level average performance and visual analytics

Allowed numeric categories:
    - assignment_i
    - cat_i
    - group_cat_i
    - group_project_i (optional)
    - exam_i
"""

import json
import matplotlib.pyplot as plt
from grades.assignments import compute_assignment_score
from grades.cats import compute_cat_score
from grades.exams import compute_exam_score

DATA_PATH = "data/registry.json"

# =====================================================
# 🔹 MAX SCORES (modifiable at the top)
# =====================================================
OUT_OF = {
    "assignment": 10,
    "cat": 20,
    "group_cat": 20,
    "group_project": 20,  # optional
    "exam": 60
}

# =====================================================
# 🔹 LETTER GRADE DETERMINATION
# =====================================================
def grade_letter(score, out_of):
    """Return letter grade based on score scale."""
    if out_of == 10:
        if score >= 7: return "A"
        elif score >= 5: return "B"
        elif score >= 4: return "C"
        elif score >= 3: return "D"
        else: return "E"
    elif out_of == 20:
        if score >= 17: return "A"
        elif score >= 14: return "B"
        elif score >= 10: return "C"
        elif score >= 7: return "D"
        else: return "E"
    elif out_of == 60:
        if score >= 51: return "A"
        elif score >= 45: return "B"
        elif score >= 38: return "C"
        elif score >= 33: return "D"
        else: return "E"
    return "N/A"

# =====================================================
# 🔹 CLASS-LEVEL GRADE CALCULATION
# =====================================================
def calculate_grades():
    """Calculates and prints each student's overall weighted grade."""
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    print("\n📊 CURRENT GRADES REPORT")
    print("=" * 80)

    for student in data:
        name = student.get("name", "Unknown")
        a = compute_assignment_score(student)
        c = compute_cat_score(student)
        e = compute_exam_score(student)
        total = a + c + e

        print(f"{name:25} | Assignments: {a:5.2f}% | CATs: {c:5.2f}% | Exams: {e:5.2f}% | TOTAL: {total:6.2f}%")

    print("=" * 80)


# =====================================================
# 🔹 INDIVIDUAL STUDENT DETAILED REPORT
# =====================================================
def calculate_student_grade(student):
    """Display detailed grade report for one student."""
    print("\n📊 DETAILED GRADE REPORT")
    print("=" * 60)
    print(f"Name       : {student.get('name', 'Unknown')}")
    print(f"Email      : {student.get('email', 'N/A')}")
    print(f"School ID  : {student.get('school_id', 'N/A')}")
    print("-" * 60)

    def normalize(prefix):
        """Collect all numeric fields matching a given prefix."""
        return {
            k: (v if isinstance(v, (int, float)) else 0)
            for k, v in student.items()
            if k.lower().startswith(prefix)
        }

    # Collect all categories dynamically
    assignments = normalize("assignment_")
    cats = normalize("cat_")
    group_cats = normalize("group_cat_")
    group_projects = normalize("group_project_")
    exams = normalize("exam_")

    def print_section(title, data, out_of):
        print(f"\n📘 {title}:")
        if not data:
            print("   ⚠️ No records found.")
            return
        for k, v in sorted(data.items()):
            print(f"   {k:<25} {v:.2f} / {out_of}")

    print_section("Assignments", assignments, OUT_OF["assignment"])
    print_section("Individual CATs", cats, OUT_OF["cat"])
    print_section("Group CATs", group_cats, OUT_OF["group_cat"])
    print_section("Group Projects (optional)", group_projects, OUT_OF["group_project"])
    print_section("Exams", exams, OUT_OF["exam"])

    # --- Averages ---
    avg_assignment = sum(assignments.values()) / len(assignments) if assignments else 0
    avg_cat = sum(cats.values()) / len(cats) if cats else 0
    avg_group_cat = sum(group_cats.values()) / len(group_cats) if group_cats else 0
    avg_group_project = sum(group_projects.values()) / len(group_projects) if group_projects else 0
    avg_exam = sum(exams.values()) / len(exams) if exams else 0

    # --- Letter Grades ---
    grade_assignment = grade_letter(avg_assignment, OUT_OF["assignment"])
    grade_cat = grade_letter(avg_cat, OUT_OF["cat"])
    grade_group_cat = grade_letter(avg_group_cat, OUT_OF["group_cat"])
    grade_group_project = grade_letter(avg_group_project, OUT_OF["group_project"]) if group_projects else "N/A"
    grade_exam = grade_letter(avg_exam, OUT_OF["exam"])

    # --- Weighted total ---
    total = (
        (avg_assignment / OUT_OF["assignment"]) * 0.20 +
        (avg_cat / OUT_OF["cat"]) * 0.10 +
        (avg_group_cat / OUT_OF["group_cat"]) * 0.10 +
        (avg_exam / OUT_OF["exam"]) * 0.60
    ) * 100

    if group_projects:
        total += (avg_group_project / OUT_OF["group_project"]) * 0.10  # optional bonus

    print("\n" + "-" * 60)
    print(f"Average Assignment (20%)    : {avg_assignment:.2f}/{OUT_OF['assignment']}  → Grade {grade_assignment}")
    print(f"Average CAT (10%)           : {avg_cat:.2f}/{OUT_OF['cat']}  → Grade {grade_cat}")
    print(f"Average Group CAT (10%)     : {avg_group_cat:.2f}/{OUT_OF['group_cat']}  → Grade {grade_group_cat}")
    print(f"Average Group Project       : {avg_group_project:.2f}/{OUT_OF['group_project']} → Grade {grade_group_project}")
    print(f"Average Exam (60%)          : {avg_exam:.2f}/{OUT_OF['exam']} → Grade {grade_exam}")
    print("=" * 60)
    print(f"📈 FINAL GRADE (Weighted): {total:.2f}%")
    print("=" * 60 + "\n")

    return total


# =====================================================
# 🔹 CLASS ANALYTICS & VISUALIZATION
# =====================================================
def compute_class_analytics():
    """Compute and visualize class performance dynamically."""
    with open(DATA_PATH, "r") as f:
        students = json.load(f)

    if not students:
        print("⚠️ No records found.")
        return

    exclude_fields = {"name", "email", "school_id"}
    category_scores = {}

    for student in students:
        for key, value in student.items():
            if key.lower() in exclude_fields:
                continue
            if isinstance(value, (int, float)):
                category_scores.setdefault(key, []).append(value)

    avg_scores = {k: sum(v) / len(v) for k, v in category_scores.items()}

    grouped = {}
    for field, val in avg_scores.items():
        prefix = field.split("_")[0]
        grouped.setdefault(prefix, []).append(val)

    grouped_avg = {k: sum(v) / len(v) for k, v in grouped.items()}

    print("\n🏫 CLASS PERFORMANCE SUMMARY")
    print("=" * 60)
    for cat, val in grouped_avg.items():
        print(f"{cat:<20}: {val:6.2f}")
    print("=" * 60)

    # --- Visualization ---
    plt.figure(figsize=(8, 5))
    plt.bar(grouped_avg.keys(), grouped_avg.values())
    plt.title("📊 Class Average by Category")
    plt.ylabel("Average Score")
    plt.xticks(rotation=45)
    for i, (cat, val) in enumerate(grouped_avg.items()):
        plt.text(i, val + 0.5, f"{val:.1f}", ha='center')
    plt.tight_layout()
    plt.show()

    plt.figure(figsize=(6, 6))
    plt.pie(grouped_avg.values(), labels=grouped_avg.keys(), autopct='%1.1f%%', startangle=140)
    plt.title("🎯 Relative Category Performance")
    plt.show()

    return grouped_avg


# =====================================================
# 🔹 MAIN ENTRY POINT
# =====================================================
if __name__ == "__main__":
    calculate_grades()
    compute_class_analytics()
