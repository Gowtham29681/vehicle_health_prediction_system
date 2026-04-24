from flask import Flask, request, jsonify
from flask_cors import CORS
import pandas as pd
import traceback

# Services
from services.gcn_predict import predict_vehicle_health
from services.db_service import save_result, get_history

# -------------------------------
# 🔹 Initialize App
# -------------------------------
app = Flask(__name__)
CORS(app)

# -------------------------------
# 🔹 Label Mapping (IMPORTANT)
# -------------------------------
LABEL_MAP = {
    0: "Healthy",
    1: "Warning",
    2: "Breakdown"
}

# -------------------------------
# 🔹 Home Route
# -------------------------------
@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "🚗 Vehicle Health GCN API is running"
    })

# -------------------------------
# 🔹 Health Check
# -------------------------------
@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "OK"
    })

# -------------------------------
# 🔹 Prediction API
# -------------------------------
@app.route("/predict", methods=["POST"])
def predict():
    try:
        # Check file
        if 'file' not in request.files:
            return jsonify({"error": "CSV file is required"}), 400

        file = request.files['file']

        # Read CSV
        df = pd.read_csv(file)

        # 🔥 Call GCN Prediction
        result = predict_vehicle_health(df)

        # Expected:
        # result = {"class": int, "confidence": float}

        pred_class = int(result["class"])
        confidence = float(result["confidence"])

        # Map to label
        status = LABEL_MAP.get(pred_class, "Unknown")

        response_data = {
            "prediction": status,
            "class": pred_class,
            "confidence": round(confidence, 4)
        }

        # Save to DB
        save_result(response_data)

        return jsonify({
            "status": "success",
            "data": response_data
        })

    except Exception as e:
        traceback.print_exc()
        return jsonify({
            "status": "error",
            "message": str(e),
            "hint": "Check CSV format, columns, and model input size"
        }), 500


# -------------------------------
# 🔹 History API
# -------------------------------
@app.route("/history", methods=["GET"])
def history():
    try:
        records = get_history()
        return jsonify({
            "status": "success",
            "data": records
        })
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500


# -------------------------------
# 🔹 Run Server
# -------------------------------
if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)