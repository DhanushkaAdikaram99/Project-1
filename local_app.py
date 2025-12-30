import joblib
import pandas as pd
import sklearn

picking_time_model = joblib.load("picking_time_model.pkl")
loading_time_model = joblib.load("loading_time_model.pkl")

cbm = float(input("Shipment CBM: "))

predicted_picking_time = picking_time_model.predict(pd.DataFrame([cbm], columns=["CBM"]))[0][0]
print("Picking time: ",predicted_picking_time)

predicted_loading_time = loading_time_model.predict(pd.DataFrame([cbm], columns=["Sum of Cbm"]))[0][0]
print("Loading time: ", predicted_loading_time)

print("Shipment completing time: ", predicted_loading_time+predicted_picking_time)

