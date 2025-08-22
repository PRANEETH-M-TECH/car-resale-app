import joblib

# Load the trained model from training.py (make sure it's saved properly first)
model = joblib.load("models/car_price_model.pkl")

# If you want to test the pipeline, you can print
print("✅ Model loaded successfully from models/car_price_model.pkl")
