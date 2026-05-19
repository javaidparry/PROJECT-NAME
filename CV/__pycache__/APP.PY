import streamlit as st
import pickle
import numpy as np

# Load model
model = pickle.load(open('model.pkl', 'rb'))

# Title
st.title("🏠 House Price Prediction (Streamlit)")

# Inputs
area = st.number_input("Area (sq ft)", 500, 5000, 1000)
bedrooms = st.slider("Bedrooms", 1, 5, 2)
age = st.number_input("Age of House", 0, 50, 5)

# Prediction
if st.button("Predict Price"):
    input_data = np.array([[area, bedrooms, age]])
    prediction = model.predict(input_data)

    st.success(f"Estimated Price: ₹ {prediction[0]:.2f} Lakhs")
    