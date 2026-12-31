
import pandas as pd

files = [
    "project_delay_cost_overrun_summary_final_clean.csv",
    "project_risk_raw_dataset_clean.csv",
    "bim_ai_civil_engineering_dataset.csv"
]

for file in files:
    df = pd.read_csv("data/" + file)

    print("\n" + "=" * 55)
    print("FILE:", file)
    print("Rows:", len(df))
    print("Blank cells:", df.isnull().sum().sum())
    print("Duplicate rows:", df.duplicated().sum())

    print("\nNumeric column summary:")
    print(df.describe().round(2).to_string())

print("\nML DATA CHECK COMPLETED!")
