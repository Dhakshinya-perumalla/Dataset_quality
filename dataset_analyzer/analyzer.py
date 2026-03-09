import pandas as pd

def analyze_dataset(df):

    report = {}

    # Basic info
    report["num_rows"] = df.shape[0]
    report["num_columns"] = df.shape[1]

    # Column types
    report["column_types"] = df.dtypes.to_dict()

    # Missing values
    report["missing_values"] = df.isnull().sum().to_dict()

    # Duplicate rows
    report["duplicate_rows"] = df.duplicated().sum()

    # Unique values per column
    report["unique_values"] = df.nunique().to_dict()

    return report
#print(analyze_dataset(pd.read_csv("cardata.csv")))
def class_distribution(df, target_column):

    distribution = df[target_column].value_counts().to_dict()

    return distribution
