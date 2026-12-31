import pandas as pd

files = [
    "project_delay_cost_overrun_summary_final_clean.csv",
    "project_risk_raw_dataset_clean.csv",
    "bim_ai_civil_engineering_dataset.csv"
]

for file in files:
    df = pd.read_csv("data/" + file)

    print("\n" + "=" * 50)
    print("FILE:", file)
    print("Dataset Shape:", df.shape)
    print("\nColumn Data Types:")
    print(df.dtypes.to_string())

    print("\nMissing Values:")
    print(df.isnull().sum().to_string())

print("\nMODEL READINESS CHECK COMPLETED!")