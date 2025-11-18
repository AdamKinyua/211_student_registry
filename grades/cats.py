def compute_cat_score(student):
    """Computes total CAT contribution (regular CATs + group CAT)."""
    cats = [v for k, v in student.items() if k.startswith("cat_") and isinstance(v, (int, float))]
    group_cat = [v for k, v in student.items() if "group_cat" in k.lower() and isinstance(v, (int, float))]

    regular = sum(cats) / (len(cats) * 10) * 10 if cats else 0  # 10% total
    group = (sum(group_cat) / (len(group_cat) * 10) * 10) if group_cat else 0  # 10% total

    return regular + group
