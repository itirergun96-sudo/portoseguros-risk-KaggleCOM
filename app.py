# src/app.py

import streamlit as st
import pandas as pd
import joblib
import os
import numpy as np

# -----------------------
# Load model (src-safe)
# -----------------------
MODEL_PATH = os.path.join(os.path.dirname(__file__), "porto_model.pkl")
model = joblib.load(MODEL_PATH)

st.title("🚗 Porto Seguro Risk Predictor")
st.write("Sürücü özelliklerini gir → risk tahmini al")

st.info("Demo amaçlı: tüm feature’lar yerine özet giriş kullanılıyor")

# -----------------------
# Simplified user inputs
# -----------------------

ps_ind_01 = st.number_input("Driver Indicator 01", 0, 10, 2)
ps_ind_03 = st.number_input("Driver Indicator 03", 0, 15, 5)
ps_reg_01 = st.number_input("Region Score 01", 0.0, 2.0, 0.5)
ps_car_13 = st.number_input("Vehicle Score", 0.0, 2.0, 0.8)

# -----------------------
# Prediction
# -----------------------

if st.button("Predict Risk"):

    # model 57 feature bekliyor → eksikleri 0 ile doldur
    data = pd.DataFrame(
        np.zeros((1, model.n_features_in_)),
        columns=model.feature_names_in_
    )

    # kullanıcı girişlerini yerleştir
    if "ps_ind_01" in data.columns:
        data["ps_ind_01"] = ps_ind_01
    if "ps_ind_03" in data.columns:
        data["ps_ind_03"] = ps_ind_03
    if "ps_reg_01" in data.columns:
        data["ps_reg_01"] = ps_reg_01
    if "ps_car_13" in data.columns:
        data["ps_car_13"] = ps_car_13

    pred = model.predict(data)[0]

    if pred == 1:
        st.error("Prediction: High Risk Driver")
    else:
        st.success("Prediction: Low Risk Driver")
