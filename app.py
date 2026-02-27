import streamlit as st
import pickle
import numpy as np

model = pickle.load(open("model.pkl", "rb"))

st.title("House Price Prediction")

LotArea = st.number_input("Lot Area")
YearBuilt = st.number_input("Year Built")
BedroomAbvGr = st.number_input("Bedrooms")
GarageArea = st.number_input("Garage Area")
GrLivArea = st.number_input("Living Area")
FullBath = st.number_input("Full Bath")
HalfBath = st.number_input("Half Bath")
OverallQual = st.number_input("Overall Quality")
Neighborhood = st.number_input("Neighborhood (encoded number)")

if st.button("Predict Price"):
    data = np.array([[LotArea,YearBuilt,BedroomAbvGr,GarageArea,
                      GrLivArea,FullBath,HalfBath,OverallQual,Neighborhood]])
    
    prediction = model.predict(data)
    
    st.success(f"Predicted Price: {prediction[0]:,.2f}")