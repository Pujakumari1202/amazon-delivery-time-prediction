import streamlit as st
import pandas as pd
import joblib
from geopy.distance import geodesic

# -----------------------------
# Load saved model and encoder
# -----------------------------
model = joblib.load("trained_model.pkl")
ohe = joblib.load("ohe_encoder.pkl")

st.set_page_config(page_title="Delivery Time Predictor", page_icon="🚚", layout="centered")
st.title("🚚 Delivery Time Prediction App")
st.markdown("Fill in the order details and get the estimated delivery time:")

# -----------------------------
# Sidebar inputs for coordinates
# -----------------------------
st.sidebar.header("Store & Drop Location")
store_lat = st.sidebar.number_input("Store Latitude", value=22.745049)
store_lon = st.sidebar.number_input("Store Longitude", value=75.892471)
drop_lat = st.sidebar.number_input("Drop Latitude", value=22.765049)
drop_lon = st.sidebar.number_input("Drop Longitude", value=75.912471)

# -----------------------------
# Main inputs
# -----------------------------
st.header("Order Details")
order_hour = st.slider("Order Hour (0-23)", 0, 23, 12)

order_day = st.selectbox("Order Day", ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"])
traffic = st.selectbox("Traffic", ["Low", "Medium", "High", "Jam"])
weather = st.selectbox("Weather", ["Sunny", "Rainy", "Foggy", "Stormy", "Snowy"])
area = st.selectbox("Area", ["Urban", "Suburban", "Rural"])
category = st.selectbox("Category", ["Food", "Grocery", "Pharmacy", "Other"])

if st.button("🔮 Predict Delivery Time"):

    # Calculate distance in km
    distance_km = geodesic((store_lat, store_lon), (drop_lat, drop_lon)).km

    # Numeric features
    num_features = pd.DataFrame([[distance_km, order_hour]], columns=["Distance_km", "Order_Hour"])

    # Categorical features (same as used in training)
    cat_features = pd.DataFrame([[order_day, traffic, weather, area, category]],
                                columns=["Order_Day", "Traffic", "Weather", "Area", "Category"])
    
    # One-hot encode
    cat_encoded = ohe.transform(cat_features)
    cat_encoded = pd.DataFrame(cat_encoded, columns=ohe.get_feature_names_out(cat_features.columns))

    # Combine numeric + categorical
    input_data = pd.concat([num_features, cat_encoded], axis=1)

    # Predict
    prediction_minutes = model.predict(input_data)[0]

    # Convert minutes to days + hours
    days = int(prediction_minutes // 1440)            # full days
    hours = int((prediction_minutes % 1440) // 60)   # remaining hours

    st.success(f"⏱️ Estimated Delivery Time: **{days} days {hours} hours**")
