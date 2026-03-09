def dataset_score(report):

    score = 100

    # Missing values penalty
    total_missing = sum(report["missing_values"].values())
    if total_missing > 0:
        score -= 10

    # Duplicate penalty
    if report["duplicate_rows"] > 0:
        score -= 10

    # Too many columns penalty
    if report["num_columns"] > 50:
        score -= 5

    return score
