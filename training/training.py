import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.linear_model import LinearRegression
import joblib
import os

# Load dataset
df = pd.read_csv(os.path.join("data", "cardataset.csv"))

# Encode categorical columns
label_encoders = {}
categorical_cols = ['Fuel_Type', 'Transmission', 'Owner_Type']

for col in categorical_cols:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col])
    label_encoders[col] = le

# Features and target
X = df[['Age', 'KMs_Driven', 'Fuel_Type', 'Transmission', 'Owner_Type']]
y = df['Resale_Price']

# Split into train and test
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train model
model = LinearRegression()
model.fit(X_train, y_train)

# Save model & encoders
os.makedirs("models", exist_ok=True)
joblib.dump(model, "models/car_price_model.pkl")
joblib.dump(label_encoders, "models/label_encoders.pkl")

print("✅ Training complete! Model saved in models/")
