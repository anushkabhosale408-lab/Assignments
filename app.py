from flask import Flask, request, jsonify
import joblib
import pandas as pd
import os

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_DIR = os.path.join(BASE_DIR, "Models")

cost_model = joblib.load(os.path.join(MODEL_DIR, "best_cost_model.pkl"))
duration_model = joblib.load(os.path.join(MODEL_DIR, "best_duration_model.pkl"))

@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "SKE IntelliPower Prediction API is Running"
    })

@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({"error": "JSON input is required"}), 400

        budget = data.get("planned_budget")
        timeline = data.get("estimated_timeline_months")

        if budget is None or timeline is None:
            return jsonify({"error": "Both inputs are required"}), 400

        budget = float(budget)
        timeline = float(timeline)

        if not (budget > 0 and timeline > 0):
            return jsonify({"error": "Budget and timeline must be positive"}), 400

        if not (budget < float("inf") and timeline < float("inf")):
            return jsonify({"error": "Inputs must be finite numbers"}), 400

        sample = pd.DataFrame({
            "Estimated_Timeline_Months": [timeline],
            "Planned_Budget": [budget]
        })

        cost = float(cost_model.predict(sample)[0])
        duration = float(duration_model.predict(sample)[0])

        return jsonify({
            "estimated_cost": round(cost, 2),
            "currency": "INR",
            "estimated_duration_months": round(duration, 2)
        })

    except (ValueError, TypeError):
        return jsonify({"error": "Inputs must be valid numbers"}), 400
    except Exception:
        return jsonify({"error": "Prediction failed"}), 500

if __name__ == "__main__":
    app.run(debug=False, port=5000)