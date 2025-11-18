import json
from grades.assignments import compute_assignment_score
from grades.cats import compute_cat_score
from grades.exams import compute_exam_score

DATA_PATH = "data/registry.json"

def calculate_grades():
    """Calculates and prints each student's overall grade."""
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    print("\n📊 CURRENT GRADES REPORT")
    print("=" * 60)

    for student in data:
        name = student.get("name", "Unknown")
        a = compute_assignment_score(student)
        c = compute_cat_score(student)
        e = compute_exam_score(student)
        total = a + c + e

        print(f"{name:25} | Assignments: {a:5.2f}% | CATs: {c:5.2f}% | Exams: {e:5.2f}% | TOTAL: {total:6.2f}%")

    print("=" * 60)


def calculate_student_grade(student):
    """
    Calculates and displays a detailed grade report for a student.
    Handles missing values (treats None as 0) and prints section grades.

    Weighting:
        - Assignments (each out of 10) → 20%
        - Individual CATs (each out of 10) → 10%
        - Group CATs (each out of 10) → 10%
        - Exams (each out of 100) → 60%

    Letter Grade Scales:
        For sections out of 10:
            7–10  → A
            5–6   → B
            4–5   → C
            3–4   → D
            <2    → E

        For sections out of 20:
            17–20 → A
            14–16 → B
            10–13 → C
            7–10  → D
            <7    → E

        For exams (out of 100):
            51–60 → A
            45–50 → B
            38–44 → C
            33–37 → D
            <33   → E
    """

    print("\n📊 DETAILED GRADE REPORT")
    print("=" * 60)
    print(f"Name       : {student.get('name', 'Unknown')}")
    print(f"Email      : {student.get('email', 'N/A')}")
    print(f"School ID  : {student.get('school_id', 'N/A')}")
    print("-" * 60)

    # --- Helper: normalize None → 0 ---
    def normalize_scores(key_part):
        data = {k: (v if isinstance(v, (int, float)) else 0)
                for k, v in student.items()
                if key_part in k.lower()}
        return data

    # --- Helper: determine letter grade ---
    def grade_letter(score, out_of):
        if out_of == 10:
            if score >= 7:
                return "A"
            elif score >= 5:
                return "B"
            elif score >= 4:
                return "C"
            elif score >= 3:
                return "D"
            else:
                return "E"
        elif out_of == 20:
            if score >= 17:
                return "A"
            elif score >= 14:
                return "B"
            elif score >= 10:
                return "C"
            elif score >= 7:
                return "D"
            else:
                return "E"
        elif out_of == 100:
            if score >= 51:
                return "A"
            elif score >= 45:
                return "B"
            elif score >= 38:
                return "C"
            elif score >= 33:
                return "D"
            else:
                return "E"
        else:
            return "N/A"

    # --- Extract sections ---
    assignments = normalize_scores("assignment")
    cats = {k: (v if isinstance(v, (int, float)) else 0)
            for k, v in student.items()
            if "cat" in k.lower() and "group" not in k.lower()}
    group_cats = {k: (v if isinstance(v, (int, float)) else 0)
                  for k, v in student.items()
                  if "group cat" in k.lower()}
    exams = normalize_scores("exam")

    # --- Print raw scores ---
    def print_section(title, data_dict, out_of):
        print(f"\n📘 {title}:")
        if not data_dict:
            print("   ⚠️ No records found.")
            return
        for k, v in sorted(data_dict.items()):
            print(f"   {k:<20} {v:.2f} / {out_of}")

    print_section("Assignments (each out of 10)", assignments, 10)
    print_section("Individual CATs (each out of 10)", cats, 10)
    print_section("Group CATs (each out of 10)", group_cats, 10)
    print_section("Exams (each out of 100)", exams, 100)

    # --- Compute averages ---
    avg_assignment = sum(assignments.values()) / len(assignments) if assignments else 0
    avg_cat = sum(cats.values()) / len(cats) if cats else 0
    avg_group_cat = sum(group_cats.values()) / len(group_cats) if group_cats else 0
    avg_exam = sum(exams.values()) / len(exams) if exams else 0

    # --- Section letter grades ---
    grade_assignment = grade_letter(avg_assignment, 10)
    grade_cat = grade_letter(avg_cat, 10)
    grade_group_cat = grade_letter(avg_group_cat, 10)
    grade_exam = grade_letter(avg_exam, 100)

    # --- Compute weighted total ---
    total = (
        (avg_assignment / 10) * 0.20 +
        (avg_cat / 10) * 0.10 +
        (avg_group_cat / 10) * 0.10 +
        (avg_exam / 100) * 0.60
    ) * 100

    # --- Final report ---
    print("\n" + "-" * 60)
    print(f"Average Assignment (20%)   : {avg_assignment:.2f}/10   → Grade {grade_assignment}")
    print(f"Average CAT (10%)          : {avg_cat:.2f}/10   → Grade {grade_cat}")
    print(f"Average Group CAT (10%)    : {avg_group_cat:.2f}/10   → Grade {grade_group_cat}")
    print(f"Average Exam (60%)         : {avg_exam:.2f}/100  → Grade {grade_exam}")
    print("=" * 60)
    print(f"📈 FINAL GRADE (Weighted): {total:.2f}%")
    print("=" * 60 + "\n")

    return total



if __name__ == "__main__":
    calculate_grades()
