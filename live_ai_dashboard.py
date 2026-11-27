
import streamlit as st
import serial
import time
import pandas as pd
from sklearn.ensemble import IsolationForest

# Dashboard configuration
st.set_page_config(
    page_title="AI Environmental Monitoring",
    page_icon="🌍",
    layout="wide"
)

st.title("AI-Based Environmental Monitoring System")
st.write("Arduino UNO + DHT11 + MQ-135 + Machine Learning")

# Serial port settings
SERIAL_PORT = "COM8"  # Change this to your Arduino COM port
BAUD_RATE = 9600

# Dashboard controls
st.sidebar.header("Settings")
start = st.sidebar.button("Start Live Monitoring")
stop = st.sidebar.button("Stop Monitoring")

if "running" not in st.session_state:
    st.session_state.running = False

if start:
    st.session_state.running = True

if stop:
    st.session_state.running = False

# Display areas
temp_box = st.empty()
humidity_box = st.empty()
mq_box = st.empty()
status_box = st.empty()
chart_area = st.empty()

if st.session_state.running:

    try:
        arduino = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=2)
        time.sleep(2)

        readings = []

        st.success("Arduino connected successfully!")

        while st.session_state.running:

            line = arduino.readline().decode(
                "utf-8", errors="replace"
            ).strip()

            values = line.split(",")

            if len(values) != 4 or values[0] == "Time_ms":
                continue

            try:
                temperature = float(values[1])
                humidity = float(values[2])
                mq135 = float(values[3])

                if temperature <= 0:
                    continue

                readings.append([
                    temperature, humidity, mq135
                ])

                temp_box.metric("Temperature", f"{temperature:.1f} °C")
                humidity_box.metric("Humidity", f"{humidity:.1f}%")
                mq_box.metric("MQ-135 Raw", f"{mq135:.0f}")

                if len(readings) >= 20:
                    model = IsolationForest(
                        contamination=0.05,
                        random_state=42
                    )

                    model.fit(readings)
                    prediction = model.predict([readings[-1]])

                    if prediction[0] == -1:
                        status_box.warning(
                            "Potential Anomaly Detected!"
                        )
                    else:
                        status_box.success("Normal Reading")

                else:
                    status_box.info(
                        f"Collecting data for ML analysis: "
                        f"{len(readings)}/20 readings"
                    )

                chart_data = pd.DataFrame(
                    readings,
                    columns=[
                        "Temperature",
                        "Humidity",
                        "MQ135 Raw"
                    ]
                )

                chart_area.line_chart(chart_data)

            except ValueError:
                continue

        arduino.close()

    except serial.SerialException as error:
        st.error(f"Arduino connection error: {error}")

else:
    st.info("Click Start Live Monitoring to begin.")
