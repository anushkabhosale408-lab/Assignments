import pandas as pd

# Cost and Duration Dataset
df1 = pd.read_csv("data/project_delay_cost_overrun_summary_final_clean.csv")

cost_features = [
    "Estimated_Timeline_Months",
    "Planned_Budget"
]

duration_features = [
    "Estimated_Timeline_Months",
    "Planned_Budget"
]

print("\nCOST PREDICTION")
print("Input Features:", cost_features)
print("Target: Actual_Cost")

print("\nDURATION PREDICTION")
print("Input Features:", duration_features)
print("Target: Actual_Duration_Months")


# Risk Prediction Dataset
df2 = pd.read_csv("data/project_risk_raw_dataset_clean.csv")

risk_features = df2.drop(
    columns=["Project_ID", "Risk_Level"]
)

print("\nRISK PREDICTION")
print("Number of Input Features:", len(risk_features.columns))
print("Target: Risk_Level")
print("\nRisk Level Distribution:")
print(df2["Risk_Level"].value_counts())


print("\nFEATURE SELECTION CHECK COMPLETED!")