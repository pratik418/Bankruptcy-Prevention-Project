from flask import Flask, request, jsonify
import joblib

app = Flask(__name__)

# load trained model
model = joblib.load("model/model.pkl")


@app.route("/")
def home():
    return {"message": "Bankruptcy Prediction API Running"}


@app.route("/predict", methods=["POST"])
def predict():

    data = request.json

    features = [[
        float(data["industrial_risk"]),
        float(data["management_risk"]),
        float(data["financial_flexibility"]),
        float(data["credibility"]),
        float(data["competitiveness"]),
        float(data["operating_risk"])
    ]]

    # prediction
    prediction = model.predict(features)[0]

    # probability
    probability = model.predict_proba(features)[0][1]

    result = "Bankruptcy" if prediction == 1 else "Non-Bankruptcy"

    return jsonify({
        "prediction": result,
        "bankruptcy_probability": round(probability * 100, 2)
    })


if __name__ == "__main__":
    app.run(debug=True)