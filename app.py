
from flask import Flask, render_template, request, jsonify
import joblib
import re
import os

# Initialize Flask
app = Flask(__name__)

# Load trained ML model
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "phishing_model.pkl")

model = joblib.load(MODEL_PATH)


# Extract email features
def extract_features(text):
    text = str(text)

    url_count = len(
        re.findall(r'https?://|www\.', text.lower())
    )

    processed_text = text + (" suspiciousurl" * url_count)

    return processed_text


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Email prediction API
@app.route("/predict", methods=["POST"])
def predict():

    try:
        data = request.get_json(silent=True) or {}

        email_text = data.get("email", "").strip()

        if not email_text:
            return jsonify({
                "error": "Please enter email content."
            }), 400

        processed_text = extract_features(email_text)

        prediction = model.predict([processed_text])[0]

        if prediction == "phishing":
            result = "Phishing"
            message = (
                "Warning! This email may be a phishing attempt. "
                "Avoid clicking suspicious links."
            )
        else:
            result = "Safe"
            message = (
                "This email appears safe according to the model. "
                "Always verify the sender."
            )

        return jsonify({
            "prediction": result,
            "message": message
        })

    except Exception as error:
        return jsonify({
            "error": str(error)
        }), 500


# Start application
if __name__ == "__main__":

    print("====================================")
    print(" PHISHING EMAIL DETECTION SYSTEM")
    print("====================================")
    print("Flask application starting...")

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )
