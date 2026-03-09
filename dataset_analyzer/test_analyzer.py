import pandas as pd
from analyzer import analyze_dataset
from scorer import dataset_score

df = pd.read_csv("cardata.csv")

report = analyze_dataset(df)

score = dataset_score(report)

print("Dataset Report:")
print(report)

print("\nDataset Score:", score)