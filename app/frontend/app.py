import requests
import streamlit as st

API_URL = "http://127.0.0.1:8000/predict"


INPUTS = {
    "velocity": ("Velocity (km/h)", 50.0),
    "elevation": ("Elevation (m)", 520.0),
    "throttle": ("Throttle (%)", 30.0),
    "motor_torque": ("Motor torque (Nm)", 40.0),
    "acceleration": ("Acceleration (m/s²)", 0.3),
    "regen_signal": ("Regenerative braking signal", 0.0),
    "battery_temp": ("Battery temperature (°C)", 20.0),
    "max_battery_temp": ("Max battery temperature (°C)", 21.0),
    "ambient_temp": ("Ambient temperature (°C)", 23.0),
    "cabin_temp": ("Cabin temperature (°C)", 22.0),
    "heating_power_can": ("Heating power CAN (kW)", 0.0),
    "requested_heating_power": ("Requested heating power (W)", 0.0),
    "aircon_power": ("AirCon power (kW)", 0.3),
    "heater_signal": ("Heater signal", 0.0),
    "heat_exchanger_temp": ("Heat exchanger temperature (°C)", 25.0),
}

PRIMARY_INPUTS = {"motor_torque", "velocity", "throttle", "acceleration"}

st.title("Battery Power Prediction")

columns = st.columns(3)
values = {name: example for name, (label, example) in INPUTS.items()}
st.subheader("Main inputs")
columns = st.columns(3)
for i, (name, (label, example)) in enumerate(INPUTS.items()):
    if name in PRIMARY_INPUTS:
        with columns[i % 3]:
            values[name] = columns[i % 3].number_input(label, value=example)

with st.expander("Advanced inputs"):
    columns = st.columns(3)
    for i, (name, (label, example)) in enumerate(INPUTS.items()):
        if name not in PRIMARY_INPUTS:
            with columns[i % 3]:
                values[name] = columns[i % 3].number_input(label, value=example)

if st.button("Predict", type="primary"):
    try:
        response = requests.post(API_URL, json=values, timeout=10)
    except requests.RequestException:
        st.error("Cannot reach the API. Is the backend running?")
        st.stop()

    if response.status_code == 200:
        result = response.json()
        st.success(f"Predicted battery power: {result['battery_power_kw']} kW")
    elif response.status_code == 422:
        for message in response.json().get("errors", []):
            st.error(message)
    else:
        st.error(f"Error {response.status_code}: {response.text}")
