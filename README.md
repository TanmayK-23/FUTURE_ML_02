# Customer Churn Prediction System

This project implements an end-to-end **Customer Churn Prediction System** using machine learning.  
The goal is to identify customers who are likely to stop using a service and provide actionable insights that businesses can use to improve customer retention.

---

## 📌 Problem Statement

Customer churn is a major challenge in subscription-based industries such as telecom, banking, and SaaS.  
Retaining existing customers is significantly more cost-effective than acquiring new ones.

This project predicts the **probability of churn for individual customers** based on demographic details, service usage patterns, and billing information.

---

## 📊 Dataset

- **Dataset:** Telco Customer Churn Dataset (Kaggle)
- **Records:** 7,043 customers
- **Target Variable:** `Churn` (Yes / No)

---

## 🛠️ Tech Stack

- Python
- Pandas, NumPy
- Scikit-learn
- Matplotlib & Seaborn (EDA & visualization)
- Streamlit (interactive demo)
- Joblib (model persistence)

---

## 🔍 Project Workflow

1. **Data Understanding & EDA**
   - Explored churn distribution and key drivers
   - Identified strong churn signals such as contract type and tenure

2. **Data Cleaning & Feature Engineering**
   - Fixed data type issues (`TotalCharges`)
   - Encoded categorical variables
   - Engineered tenure-based features

3. **Modeling**
   - Trained Logistic Regression and Random Forest models
   - Evaluated using precision, recall, F1-score, and ROC-AUC
   - Selected Logistic Regression based on better ROC-AUC and interpretability

4. **Explainability**
   - Analyzed model coefficients to identify churn-increasing and churn-reducing factors
   - Interpreted contract types using baseline category logic

5. **Deployment**
   - Deployed the trained model using Streamlit
   - Displayed churn probability for a sample customer

---

## 📈 Model Performance (Logistic Regression)

- **ROC-AUC:** ~0.84
- **Recall (Churn):** ~0.53
- **Accuracy:** ~0.80

Logistic Regression was chosen for its balance of performance and explainability.

---

## 🔑 Key Insights

- Customers on **month-to-month contracts** have the highest churn risk
- Long-term contracts significantly reduce churn probability
- Short-tenure customers are more likely to churn
- Higher monthly charges increase churn risk when perceived value is low

---

## 💡 Business Recommendations

- Encourage customers to move from month-to-month to long-term contracts
- Focus on customer engagement during the first year
- Bundle value-added services to improve perceived value
- Proactively target high-risk customers identified by the model

---

## 🚀 Streamlit Demo

A lightweight Streamlit app demonstrates model deployment and churn probability prediction for a sample customer.

### Run the app locally:
```bash
pip install -r requirements.txt
streamlit run app.py

## 📁 Project Structure

churn-prediction/
│
├── app.py                      # Streamlit application
├── logistic_model.pkl          # Trained Logistic Regression model
├── model_features.pkl          # Feature list used during training
├── requirements.txt            # Project dependencies
│
├── data/
│   └── raw/
│       └── telco_churn.csv     # Dataset
│
├── notebooks/
│   └── 01_data_understanding.ipynb
│
└── README.md