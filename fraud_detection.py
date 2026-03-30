import streamlit as st
import pandas as pd
import joblib

model = joblib.load('fraud_detection_model.pkl')

st.title("Fraud Detection Prediction App")

st.markdown("Please enter the following details to predict whether a transaction is fraudulent or not:")

st.divider()

transaction_type = st.selectbox("Transaction Type", ["PAYMENT", "TRANSFER", "CASH_OUT", "DEBIT", "CREDIT"]) 
amount = st.number_input("Transaction Amount", min_value=0.0, value=1000.0)
old_balance = st.number_input("Old Balance (Sender)", min_value=0.0, value=10000.0)
new_balance = st.number_input("New Balance (Sender)", min_value=0.0, value=9000.0)
old_balance_dest = st.number_input("Old Balance (Receiver)", min_value=0.0, value=0.0)
new_balance_dest = st.number_input("New Balance (Receiver)", min_value=0.0, value=0.0)

if st.button("Predict"):
    input_data = pd.DataFrame({
        'type': transaction_type,
        'amount': amount,
        'oldbalanceOrg': old_balance,
        'newbalanceOrig': new_balance,
        'oldbalanceDest': old_balance_dest,
        'newbalanceDest': new_balance_dest
    })
    
    prediction = model.predict(input_data)
    
    prediction = st.subheader(f"Prediction Result: '{int(prediction[0])}'")

    if prediction == 1:
        st.error("The transaction is predicted to be FRAUDULENT.")
    else:
        st.success("The transaction is predicted to be LEGITIMATE.")