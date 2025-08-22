import os
import joblib
import pandas as pd
from flask import Flask, render_template, request

app = Flask(__name__)

# Path to model file
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "models", "car_price_pipeline.pkl")

# ✅ Load model
print("📦 Loading ML model...")
model = joblib.load(MODEL_PATH)
print("✅ Model loaded successfully!")

@app.route("/", methods=["GET", "POST"])
def index():
    predicted_price = None
    if request.method == "POST":
        try:
            # Collect form data
            data = {
                "Age": int(request.form["Age"]),
                "KMs_Driven": int(request.form["KMs_Driven"]),
                "Fuel_Type": request.form["Fuel_Type"],
                "Transmission": request.form["Transmission"],
                "Owner_Type": request.form["Owner_Type"],
                "Company": request.form["Company"],
                "Model": request.form["Model"]
            }

            # Convert into DataFrame
            input_df = pd.DataFrame([data])

            # Make prediction
            prediction = model.predict(input_df)[0]
            predicted_price = round(float(prediction), 2)

        except Exception as e:
            predicted_price = f"Error: {str(e)}"

    return render_template("index.html", predicted_price=predicted_price)

if __name__ == "__main__":
    print("🚀 Flask app is starting...")
    app.run(debug=True)
