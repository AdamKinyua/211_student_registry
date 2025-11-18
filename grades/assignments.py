def compute_assignment_score(student):
    """Computes total assignment contribution (20% of total grade)."""
    assignments = [v for k, v in student.items() if k.startswith("assignment_") and isinstance(v, (int, float))]
    if not assignments:
        return 0
    avg = sum(assignments) / (len(assignments) * 10)  # normalize /10
    return avg * 20  # contributes 20%
