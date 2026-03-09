import pandas as pd
from cleaner import run_cleaning_pipeline

df = pd.read_csv("cardata.csv")

clean_df = run_cleaning_pipeline(df)

print("Original Shape:", df.shape)
print("Cleaned Shape:", clean_df.shape)

clean_df.to_csv("cardata.csv", index=False)