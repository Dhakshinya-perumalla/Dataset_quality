import pandas as pd

from dataset_module import run_dataset_analysis
from cleaner import run_cleaning_pipeline


def run_full_pipeline(df):

    # Step 1: Analyze dataset
    analysis_result = run_dataset_analysis(df)

    report = analysis_result["report"]
    score = analysis_result["score"]

    # Step 2: Clean dataset
    clean_df = run_cleaning_pipeline(df)

    # Final result
    result = {
        "report": report,
        "score": score,
        "clean_dataset": clean_df
    }

    return result