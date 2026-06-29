import streamlit as st
import pandas as pd
import joblib

# Load trained model and scaler
model = joblib.load("model.pkl")
scaler = joblib.load("scaler.pkl")

# Page title
st.title("Customer Churn Prediction")

st.write("Enter customer details to predict churn")

# User inputs

age = st.number_input(
    "Age",
    min_value=18,
    max_value=100,
    value=30
)

gender_input = st.selectbox(
    "Gender",
    ["Male", "Female"]
)

tenure = st.number_input(
    "Tenure (Months)",
    min_value=0,
    max_value=100,
    value=12
)

monthlycharges = st.number_input(
    "Monthly Charges",
    min_value=0.0,
    max_value=500.0,
    value=50.0
)


# Prediction button
if st.button("Predict"):

    # Convert gender text to model format
    if gender_input == "Male":
        gender = 1
    else:
        gender = 0

    # Create dataframe with feature names
    input_data = pd.DataFrame(
        [[age, gender, tenure, monthlycharges]],
        columns=[
            'Age',
            'Gender',
            'Tenure',
            'MonthlyCharges'
        ]
    )

    # Scale input data
    scaled_data = scaler.transform(input_data)

    # Keep feature names after scaling
    scaled_data = pd.DataFrame(
        scaled_data,
        columns=[
            'Age',
            'Gender',
            'Tenure',
            'MonthlyCharges'
        ]
    )

    # Prediction
    prediction = model.predict(scaled_data)

    # Display result
    if prediction[0] == 1:
        st.error("⚠️ Customer is likely to Churn")
    else:
        st.success("✅ Customer is likely to Stay")