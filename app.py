import streamlit as st
import pandas as pd
import joblib
import numpy as np
import os

st.write("Current working directory:", os.getcwd())
#Load trained model
model=joblib.load('model/churn_model.pkl')

#Streamlit app
st.title("Customer Churn Predictor")
st.write("Enter customer details to predict churn risk")

#Input form


gender = st.selectbox("Gender", ["Male", "Female"])
senior = st.selectbox("Senior Citizen", ["No", "Yes"])
partner = st.selectbox("Partner", ["No", "Yes"])
dependents = st.selectbox("Dependents", ["No", "Yes"])

tenure = st.slider("Tenure (months)", 0, 72, 12)

phoneservice = st.selectbox("Phone Service", ["No", "Yes"])
internet = st.selectbox("Internet Service", ["DSL", "Fiber optic", "No"])
contract = st.selectbox("Contract Type", ["Month-to-month", "One year", "Two year"])
payment = st.selectbox("Payment Method", [
    "Electronic check", 
    "Mailed check", 
    "Bank transfer (automatic)", 
    "Credit card (automatic)"
])


monthly=st.number_input("Monthly Charges", min_value=0.0, max_value=200.0, value=70.0)
total=st.number_input("Total Charges", min_value=0.0, max_value=10000.0, value=2000.0)

if st.button('Predict Churn Risk'):
    #create input data for preprocessing
    #Note: The model was trained on encoded features, so we need to encode the input in the same way
    input_data=pd.DataFrame({
        "gender": [gender],
    "SeniorCitizen": [1 if senior == "Yes" else 0],
    "Partner": [partner],
    "Dependents": [dependents],
    "tenure": [tenure],
    "PhoneService": [phoneservice],
    "MultipleLines": ["No"],
    "InternetService": [internet],
    "OnlineSecurity": ["No"],
    "OnlineBackup": ["No"],
    "DeviceProtection": ["No"],
    "TechSupport": ["No"],
    "StreamingTV": ["No"],
    "StreamingMovies": ["No"],
    "Contract": [contract],
    "PaperlessBilling": ["Yes"],
    "PaymentMethod": [payment],
    "MonthlyCharges": [monthly],
    "TotalCharges": [total]
    })   

    #Make predictions
    prediction=model.predict(input_data)[0]
    probability=model.predict_proba(input_data)[0][1]

    st.markdown("---")

#Display results

    if prediction==1:
        st.error(f"High risk of churn! (Probability: {probability:.2%})")
        st.write("**Recommended Actions:**")
        st.write("- Offer discounts or promotions")
        st.write("- Provide personalized support")
    else:
        st.success(f"Low risk of churn! (Probability: {probability:.2%})")
        st.write("**Recommended Actions:**")
        st.write("- Continue regular engagement")
        st.write("- Offer loyalty rewards")

st.markdown("---")
st.write("Model accuracy:82% (based on test set)")
