import os
import joblib
import pandas as pd
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import LabelEncoder, OneHotEncoder, StandardScaler
from sklearn.linear_model import LinearRegression

# Load dataset
df = pd.read_csv(os.path.join("data", "cardataset.csv"))

# Features & target
X = df.drop("Resale_Price", axis=1)
y = df["Resale_Price"]

# Categorical & numeric columns
categorical_cols = ["Fuel_Type", "Transmission", "Owner_Type"]
numeric_cols = ["Age", "KMs_Driven"]

# Preprocessor
preprocessor = ColumnTransformer(
    transformers=[
        ("num", StandardScaler(), numeric_cols),
        ("cat", OneHotEncoder(handle_unknown="ignore"), categorical_cols)
    ]
)

# Full pipeline
pipeline = Pipeline(steps=[
    ("preprocessor", preprocessor),
    ("model", LinearRegression())
])

# Train pipeline
pipeline.fit(X, y)

# Save pipeline
os.makedirs("models", exist_ok=True)
joblib.dump(pipeline, "models/car_price_pipeline.pkl")

print("✅ Pipeline exported successfully to models/car_price_pipeline.pkl")
