import pandas as pd
from sklearn.model_selection import train_test_split

df = pd.read_csv(
    "data/project_delay_cost_overrun_summary_final_clean.csv"
)

# Cost Prediction
X_cost = df[[
    "Estimated_Timeline_Months",
    "Planned_Budget"
]]

y_cost = df["Actual_Cost"]

X_cost_train, X_cost_test, y_cost_train, y_cost_test = train_test_split(
    X_cost, y_cost, test_size=0.2, random_state=42
)

print("COST PREDICTION DATA")
print("Training Records:", len(X_cost_train))
print("Testing Records:", len(X_cost_test))


# Duration Prediction
X_duration = df[[
    "Estimated_Timeline_Months",
    "Planned_Budget"
]]

y_duration = df["Actual_Duration_Months"]

X_duration_train, X_duration_test, y_duration_train, y_duration_test = train_test_split(
    X_duration, y_duration, test_size=0.2, random_state=42
)

print("\nDURATION PREDICTION DATA")
print("Training Records:", len(X_duration_train))
print("Testing Records:", len(X_duration_test))

print("\nDATA PREPARATION COMPLETED!")