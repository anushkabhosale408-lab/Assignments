import pandas as pd

# Dataset 1: Cost and Duration Prediction
df1 = pd.read_csv("data/project_delay_cost_overrun_summary_final_clean.csv")

print("\nCOST AND DURATION PREDICTION")
print("Available Columns:")
print(df1.columns.tolist())

print("\nCost Prediction Target: Actual_Cost")
print("Duration Prediction Target: Actual_Duration_Months")


# Dataset 2: Risk Prediction
df2 = pd.read_csv("data/project_risk_raw_dataset_clean.csv")

print("\nRISK PREDICTION")
print("Available Columns:")
print(df2.columns.tolist())

print("\nRisk Prediction Target: Risk_Level")


# Dataset 3: BIM Dataset
df3 = pd.read_csv("data/bim_ai_civil_engineering_dataset.csv")

print("\nBIM DATASET")
print("Available Columns:")
print(df3.columns.tolist())

print("\nBIM Risk Target: Risk_Level")

print("\nTARGET SELECTION CHECK COMPLETED!")