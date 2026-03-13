import streamlit as st
import requests
import pandas as pd

st.set_page_config(
    page_title="Bankruptcy Prevention System",
    page_icon="💼",
    layout="wide"
)

st.title("💼 Bankruptcy Prevention Prediction System")

st.markdown("""
Enter risk values **0, 0.5, or 1** to predict bankruptcy probability.
""")

# Sidebar inputs
st.sidebar.header("Company Risk Inputs")

industrial_risk = st.sidebar.selectbox("Industrial Risk", [0, 0.5, 1])
management_risk = st.sidebar.selectbox("Management Risk", [0, 0.5, 1])
financial_flexibility = st.sidebar.selectbox("Financial Flexibility", [0, 0.5, 1])
credibility = st.sidebar.selectbox("Credibility", [0, 0.5, 1])
competitiveness = st.sidebar.selectbox("Competitiveness", [0, 0.5, 1])
operating_risk = st.sidebar.selectbox("Operating Risk", [0, 0.5, 1])

predict_button = st.sidebar.button("Predict")

# Input summary
st.subheader("Input Summary")

input_df = pd.DataFrame({
    "Industrial Risk":[industrial_risk],
    "Management Risk":[management_risk],
    "Financial Flexibility":[financial_flexibility],
    "Credibility":[credibility],
    "Competitiveness":[competitiveness],
    "Operating Risk":[operating_risk]
})

st.table(input_df)

# Prediction
if predict_button:

    data = {
        "industrial_risk": industrial_risk,
        "management_risk": management_risk,
        "financial_flexibility": financial_flexibility,
        "credibility": credibility,
        "competitiveness": competitiveness,
        "operating_risk": operating_risk
    }

    try:

        response = requests.post(
            "http://127.0.0.1:5000/predict",
            json=data
        )

        result = response.json()

        prediction = result["prediction"]
        probability = result["bankruptcy_probability"]

        st.subheader("Prediction Result")

        if prediction == "Bankruptcy":
            st.error("⚠️ Bankrupt - Company is at high risk of bankruptcy")
        else:
            st.success("✅ Non-Bankrupt - Company is financially stable")

        st.metric(
            label="Bankruptcy Probability",
            value=f"{probability}%"
        )

        st.progress(probability/100)

    except:
        st.warning("⚠️ Flask API is not running")