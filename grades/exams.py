def compute_exam_score(student):
    """Computes main exam contribution (60% of total grade)."""
    exams = [v for k, v in student.items() if "exam" in k.lower() and isinstance(v, (int, float))]
    if not exams:
        return 0
    avg_exam = sum(exams) / len(exams) / 100  # assuming exams are out of 100
    return avg_exam * 60
