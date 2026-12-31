import pandas as pd

# Cost and Duration Dataset
df1 = pd.read_csv(
    "data/project_delay_cost_overrun_summary_final_clean.csv"
)

print("\nCOST TARGET ANALYSIS")
print(df1[["Actual_Cost", "Actual_Duration_Months"]].describe())


# Risk Dataset
df2 = pd.read_csv(
    "data/project_risk_raw_dataset_clean.csv"
)

print("\nRISK TARGET ANALYSIS")
print(df2["Risk_Level"].value_counts())


# BIM Dataset
df3 = pd.read_csv(
    "data/bim_ai_civil_engineering_dataset.csv"
)

print("\nBIM RISK TARGET ANALYSIS")
print(df3["Risk_Level"].value_counts())

print("\nTARGET ANALYSIS COMPLETED!")