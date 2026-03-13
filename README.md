💼 Bankruptcy Prevention System
📌 Project Overview

The Bankruptcy Prevention System is a Machine Learning application that predicts whether a company is likely to go bankrupt based on several business risk indicators.

The system uses a Logistic Regression model trained on financial risk data and provides predictions through:

Flask API (backend service)

Streamlit Web Application (user interface)

Users can input company risk parameters and receive:

Bankruptcy / Non-Bankruptcy prediction

Probability (%) of bankruptcy

📊 Dataset Description

The dataset contains 250 companies and 7 variables.

Feature	Description
Industrial Risk	Risk level in industry (0 = low, 0.5 = medium, 1 = high)
Management Risk	Management quality risk
Financial Flexibility	Company's ability to adapt financially
Credibility	Trustworthiness of company
Competitiveness	Market competitiveness
Operating Risk	Risk in daily operations
Class	Bankruptcy / Non-Bankruptcy

Target variable:

0 → Non-Bankruptcy
1 → Bankruptcy
⚙️ Technologies Used

Python

Scikit-learn

Pandas

Flask

Streamlit

Joblib

🧠 Machine Learning Models Tested

The following models were evaluated:

Logistic Regression

Decision Tree

Random Forest

K-Nearest Neighbors (KNN)

Gradient Boosting

Final Model Selected

Logistic Regression

Reasons:

High accuracy

Interpretable

Efficient

Supports probability prediction

🏗 Project Structure
bankruptcy_prevention
│
├── data
│   └── bankruptcy-prevention.xlsx
│
├── model
│   └── model.pkl
│
├── notebooks
│   └── bankruptcy_analysis.ipynb
│
├── src
│   ├── train.py
│   ├── app.py
│   ├── streamlit_app.py
│   │
│   └── utils
│       ├── preprocess.py
│       └── helper.py
│
└── requirements.txt
🔄 System Workflow
User Input (Streamlit)
        ↓
HTTP Request
        ↓
Flask API
        ↓
Machine Learning Model (model.pkl)
        ↓
Prediction + Probability
        ↓
Result Displayed in Streamlit
🚀 How to Run the Project


1️⃣ Install dependencies
pip install -r requirements.txt

2️⃣ Train the model
python src/train.py

This generates:
model/model.pkl


3️⃣ Start Flask API
python src/app.py

API runs at:

http://127.0.0.1:5000


4️⃣ Run Streamlit UI
streamlit run src/streamlit_app.py


📈 Example Prediction Output
Prediction Result

⚠️ Company is likely to go bankrupt

Bankruptcy Probability
92.3%

or

Prediction Result

✅ Company is financially stable

Bankruptcy Probability
7.4%
🎯 Key Features

✔ Machine Learning bankruptcy prediction
✔ Flask REST API for model serving
✔ Streamlit interactive UI
✔ Probability based risk prediction
✔ Modular project structure

📌 Future Improvements

Deploy the application on AWS / Heroku

Add real financial datasets

Implement risk visualization dashboards

Use advanced ensemble models

👨‍💻 Author
Pratik Sidam

Machine Learning Project for Bankruptcy Risk Prediction and Prevention.
