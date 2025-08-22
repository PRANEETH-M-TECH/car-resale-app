import requests

url = "http://127.0.0.1:5000/predict"

payload = {
    "Age": 5,
    "KMs_Driven": 45000,
    "Fuel_Type": "Petrol",
    "Transmission": "Manual",
    "Owner_Type": "First",
    "Company": "Toyota",
    "Model": "Corolla"
}

try:
    response = requests.post(url, json=payload, timeout=10)

    print("Status Code:", response.status_code)
    print("Raw Text:", response.text)   # <-- see raw response
    print("JSON Response:", response.json())  # <-- parse JSON

except requests.exceptions.RequestException as e:
    print("❌ Request failed:", e)
