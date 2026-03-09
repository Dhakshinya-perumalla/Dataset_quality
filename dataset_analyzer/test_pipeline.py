import pandas as pd
from pipeline import run_full_pipeline

df = pd.read_csv("sample_dataset.csv")

result = run_full_pipeline(df)

print("Dataset Score:", result["score"])
print("Report:", result["report"])

clean_df = result["clean_dataset"]

clean_df.to_csv("clean_dataset.csv", index=False)