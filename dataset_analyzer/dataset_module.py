import pandas as pd
from analyzer import analyze_dataset
from scorer import dataset_score

def run_dataset_analysis(df):

    # Generate report
    report = analyze_dataset(df)

    # Calculate score
    score = dataset_score(report)

    # Final output
    result = {
        "report": report,
        "score": score
    }

    return result