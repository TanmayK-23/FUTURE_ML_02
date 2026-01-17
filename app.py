import streamlit as st
import pandas as pd
import joblib

st.title("Customer Churn Prediction")

model = joblib.load("logistic_model.pkl")
features = joblib.load("model_features.pkl")

st.write("Demo: Predict churn probability for a sample customer")

input_data = pd.DataFrame([0] * len(features), index=features).T

prob = model.predict_proba(input_data)[0][1]

st.write("Predicted Churn Probability:", round(prob, 3))

st.markdown("""
### How to interpret this value
- Values closer to **1** indicate higher churn risk
- Values closer to **0** indicate lower churn risk
- Businesses can set custom thresholds (e.g., 0.4 or 0.5) to trigger retention actions
""")