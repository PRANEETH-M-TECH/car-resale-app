import os
import joblib
import pandas as pd
from flask import Flask, request, jsonify
from flask_cors import CORS

# Initialize Flask app
app = Flask(__name__)
CORS(app)

# Path to model file
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, "models", "car_price_pipeline.pkl")

# ✅ Load model using joblib
model = joblib.load(MODEL_PATH)

@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.json

        # Convert input JSON into a DataFrame with proper column names
        input_df = pd.DataFrame([{
            "Age": data["Age"],
            "KMs_Driven": data["KMs_Driven"],
            "Fuel_Type": data["Fuel_Type"],
            "Transmission": data["Transmission"],
            "Owner_Type": data["Owner_Type"],
            "Company": data["Company"],
            "Model": data["Model"]
        }])

        # Predict resale price
        prediction = model.predict(input_df)[0]

        return jsonify({
            "status": "success",
            "predicted_price": float(prediction)
        })

    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 400


if __name__ == "__main__":
    app.run(debug=True)
