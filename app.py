import streamlit as st
import pickle
import pandas as pd

model = pickle.load(open('salary_model.pkl', 'rb'))

st.title("Salary Prediction App")

exp = st.number_input("Enter Years of Experience", min_value=0.0)

if st.button("Predict Salary"):

    pred = model.predict(
        pd.DataFrame([[exp]], columns=['YearsExperience'])
    )

    st.success(f"Predicted Salary: ₹{pred[0]:,.2f}")
