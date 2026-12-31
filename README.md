# SKE IntelliPower – AI/ML Prediction Module

## 1. Project Overview
SKE IntelliPower is an AI-powered electrical contracting and project management platform.

This module uses Machine Learning to predict:
- Estimated Project Cost
- Estimated Project Duration

## 2. Machine Learning Models
Two Linear Regression models were selected:

- Cost Prediction Model – Predicts the actual project cost.
- Duration Prediction Model – Predicts the actual project duration.

## 3. Input Features
The models use the following inputs:

1. Planned Budget
2. Estimated Timeline (Months)

## 4. API Details

**Framework:** Python Flask

**Endpoint:** POST `/predict`

**Input Example:**
```json
{
  "planned_budget": 1000000,
  "estimated_timeline_months": 12
}
```

**Sample Output:**
```json
{
  "estimated_cost": 1056550.91,
  "estimated_duration_months": 12.71
}
```

## 5. API Testing Results

| Test Case | Result |
|---|---|
| Home API | Passed |
| Valid Prediction | Passed |
| Negative Input | Rejected |
| Missing Input | Rejected |
| Non-numeric Input | Rejected |

## 6. Technologies Used
- Python
- Pandas
- Scikit-learn
- Joblib
- Flask
- Google Colab

## 7. Model Files
- best_cost_model.pkl
- best_duration_model.pkl

## 8. Testing Environment
The Flask API endpoints were tested in Google Colab using Werkzeug's test client.

The API was tested successfully for valid and invalid inputs. Public deployment and website integration are pending.

## 9. Conclusion
The ML prediction module successfully predicts project cost and duration using trained Machine Learning models. It can be integrated with the SKE IntelliPower platform through the Flask API.