import joblib
import pandas as pd
from src.response_engine import generate_response

# Load models
rf_model = joblib.load("models/rf_model.pkl")
iso_model = joblib.load("models/iso_model.pkl")
scaler = joblib.load("models/scaler.pkl")
feature_columns = joblib.load("models/feature_columns.pkl")

def predict_sample(input_data):
    """
    input_data: numpy array with shape (1, n_features)
    """

    # Convert to DataFrame with correct feature names
    input_df = pd.DataFrame(input_data, columns=feature_columns)

    # Scale
    scaled_data = scaler.transform(input_df)

    # Predict attack type
    attack_prediction = rf_model.predict(scaled_data)[0]

    # Detect anomaly
    anomaly = iso_model.predict(scaled_data)[0]
    anomaly_flag = 1 if anomaly == -1 else 0

    # Generate response
    response = generate_response(attack_prediction, anomaly_flag)

    return {
        "attack_type": attack_prediction,
        "anomaly_detected": "Yes" if anomaly_flag == 1 else "No",
        "severity": response["severity"],
        "recommended_action": response["action"]
    }