import streamlit as st
import pandas as pd
import joblib

st.title("HDB Resale Price Estimator")
st.write("Predict the resale price of an HDB flat based on its details.")

model = joblib.load("rf_model.pkl")
model_columns = joblib.load("model_columns.pkl")

towns = ['ANG MO KIO', 'BEDOK', 'BISHAN', 'BUKIT BATOK', 'BUKIT MERAH', 'BUKIT PANJANG',
         'BUKIT TIMAH', 'CENTRAL AREA', 'CHOA CHU KANG', 'CLEMENTI', 'GEYLANG', 'HOUGANG',
         'JURONG EAST', 'JURONG WEST', 'KALLANG/WHAMPOA', 'MARINE PARADE', 'PASIR RIS',
         'PUNGGOL', 'QUEENSTOWN', 'SEMBAWANG', 'SENGKANG', 'SERANGOON', 'TAMPINES',
         'TOA PAYOH', 'WOODLANDS', 'YISHUN']

flat_types = ['1 ROOM', '2 ROOM', '3 ROOM', '4 ROOM', '5 ROOM', 'EXECUTIVE', 'MULTI-GENERATION']

flat_models = ['2-room', 'Adjoined flat', 'Apartment', 'DBSS', 'Improved',
               'Improved-Maisonette', 'Maisonette', 'Model A', 'Model A-Maisonette',
               'Model A2', 'Multi Generation', 'New Generation', 'Premium Apartment',
               'Premium Apartment Loft', 'Premium Maisonette', 'Simplified', 'Standard',
               'Terrace', 'Type S1', 'Type S2']

storey_map = {
    '01 TO 03': 2, '04 TO 06': 5, '07 TO 09': 8, '10 TO 12': 11,
    '13 TO 15': 14, '16 TO 18': 17, '19 TO 21': 20, '22 TO 24': 23,
    '25 TO 27': 26, '28 TO 30': 29, '31 TO 33': 32, '34 TO 36': 35,
    '37 TO 39': 38, '40 TO 42': 41, '43 TO 45': 44, '46 TO 48': 47,
    '49 TO 51': 50
}

town = st.selectbox("Town", towns)
flat_type = st.selectbox("Flat Type", flat_types)
flat_model = st.selectbox("Flat Model", flat_models)
storey_label = st.selectbox("Storey Range", list(storey_map.keys()))
floor_area_sqm = st.slider("Floor Area (sqm)", 31, 280, 90)
lease_commence_date = st.slider("Lease Commence Year", 1966, 2013, 1990)
remaining_lease = st.slider("Remaining Lease (years)", 48, 97, 70)

input_dict = {c: 0 for c in model_columns}
input_dict["floor_area_sqm"] = floor_area_sqm
input_dict["storey_range"] = storey_map[storey_label]
input_dict["lease_commence_date"] = lease_commence_date
input_dict["remaining_lease"] = remaining_lease

town_col = "town_" + town
flat_type_col = "flat_type_" + flat_type
flat_model_col = "flat_model_" + flat_model

if town_col in input_dict:
    input_dict[town_col] = 1
if flat_type_col in input_dict:
    input_dict[flat_type_col] = 1
if flat_model_col in input_dict:
    input_dict[flat_model_col] = 1

input_df = pd.DataFrame([input_dict])[model_columns]

if st.button("Predict Price"):
    prediction = model.predict(input_df)[0]
    st.write("Estimated Price: SGD $" + format(round(prediction), ","))