import joblib
import pandas as pd
import sklearn
import streamlit as st
import numpy as np

st.title("Shipment Completion Time Predictor 🚚⏱️")

cbm = st.number_input("CBM of the shipment")

picking_time_model = joblib.load("picking_time_model.pkl")
loading_time_model = joblib.load("loading_time_model.pkl")

picking_time = picking_time_model.predict(pd.DataFrame([cbm], columns=["CBM"]))[0][0]
loading_time = loading_time_model.predict(pd.DataFrame([cbm], columns=["Sum of Cbm"]))[0][0]

if cbm > 0:
    st.write("Picking time: ",np.round(picking_time,3))
    st.write("Loading time: ",np.round(loading_time,3))
    st.write("Shipment completion time: ",np.round(picking_time+loading_time,3))

else:
    st.write("Picking time: ",0)
    st.write("Loading time: ",0)
    st.write("Shipment completion time: ", 0)