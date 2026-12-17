import streamlit as st
import pandas as pd
import pickle

st.title("🏠 House Price Prediction System")
st.write("Enter property details to predict its estimated price.")

with open("house_price_model.pkl", "rb") as f:
    model = pickle.load(f)

with open("model_columns.pkl", "rb") as f:
    columns = pickle.load(f)

values = {
    "longitude": st.number_input("Longitude", value=-122.0),
    "latitude": st.number_input("Latitude", value=37.0),
    "housing_median_age": st.number_input("Housing Median Age", value=20),
    "total_rooms": st.number_input("Total Rooms", value=2000),
    "total_bedrooms": st.number_input("Total Bedrooms", value=400),
    "population": st.number_input("Population", value=1000),
    "households": st.number_input("Households", value=350),
    "median_income": st.number_input("Median Income", value=4.0)
}

ocean = st.selectbox(
    "Ocean Proximity",
    ["<1H OCEAN", "INLAND", "ISLAND", "NEAR BAY", "NEAR OCEAN"]
)

row = {col: 0 for col in columns}

for key, value in values.items():
    row[key] = value

dummy_col = "ocean_proximity_" + ocean

if dummy_col in row:
    row[dummy_col] = 1

if st.button("Predict House Price"):
    input_df = pd.DataFrame([row], columns=columns)
    prediction = model.predict(input_df)[0]
    st.success(f"Estimated House Price: ${prediction:,.2f}")
