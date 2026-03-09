import pandas as pd

def clean_dataset(df):

    # Remove duplicate rows
    df = df.drop_duplicates()

    # Fill missing values
    for column in df.columns:

        if df[column].dtype == "object":
            # Fill categorical columns with mode
            df[column] = df[column].fillna(df[column].mode()[0])
        else:
            # Fill numerical columns with mean
            df[column] = df[column].fillna(df[column].mean())

    return df
def remove_outliers(df):

    numeric_columns = df.select_dtypes(include=['number']).columns

    for col in numeric_columns:
        q1 = df[col].quantile(0.25)
        q3 = df[col].quantile(0.75)

        iqr = q3 - q1

        lower = q1 - 1.5 * iqr
        upper = q3 + 1.5 * iqr

        df = df[(df[col] >= lower) & (df[col] <= upper)]

    return df

from sklearn.utils import resample

def balance_dataset(df, target_column):

    majority = df[df[target_column] == df[target_column].mode()[0]]
    minority = df[df[target_column] != df[target_column].mode()[0]]

    minority_upsampled = resample(
        minority,
        replace=True,
        n_samples=len(majority),
        random_state=42
    )

    df_balanced = pd.concat([majority, minority_upsampled])

    return df_balanced

def run_cleaning_pipeline(df):

    df = clean_dataset(df)

    df = remove_outliers(df)

    return df