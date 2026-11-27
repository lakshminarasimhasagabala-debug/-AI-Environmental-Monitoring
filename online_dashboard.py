
import streamlit as st
import requests
import pandas as pd

st.set_page_config(
    page_title="AI Environmental Monitoring",
    page_icon="🌍",
    layout="wide"
)

st.title("AI-Based Environmental Monitoring System")
st.write("Cloud-Based Live Sensor Monitoring Dashboard")

# ThingSpeak credentials from Streamlit Secrets
CHANNEL_ID = st.secrets["THINGSPEAK_CHANNEL_ID"]
READ_API_KEY = st.secrets["THINGSPEAK_READ_API_KEY"]


@st.cache_data(ttl=15)
def get_sensor_data():
    url = f"https://api.thingspeak.com/channels/{CHANNEL_ID}/feeds.json"

    params = {
        "api_key": READ_API_KEY,
        "results": 30
    }

    response = requests.get(url, params=params, timeout=15)
    response.raise_for_status()

    return response.json()


if st.button("Refresh Sensor Readings"):
    get_sensor_data.clear()


try:
    data = get_sensor_data()
    feeds = data.get("feeds", [])

    if not feeds:
        st.warning(
            "No sensor readings available. "
            "Please check your Python cloud uploader."
        )
        st.stop()

    df = pd.DataFrame(feeds)

    # Ensure all expected fields exist
    for field in ["field1", "field2", "field3", "field4"]:
        if field not in df.columns:
            df[field] = pd.NA

    # Convert sensor values into numbers
    for field in ["field1", "field2", "field3", "field4"]:
        df[field] = pd.to_numeric(df[field], errors="coerce")

    # Find valid sensor readings
    valid_data = df.dropna(
        subset=["field1", "field2", "field3"]
    )

    if valid_data.empty:
        st.warning("No complete sensor readings received yet.")
        st.stop()

    latest = valid_data.iloc[-1]

    # Display latest sensor values
    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Temperature",
        f"{latest['field1']:.1f} °C"
    )

    col2.metric(
        "Humidity",
        f"{latest['field2']:.1f}%"
    )

    col3.metric(
        "MQ-135 Raw",
        f"{latest['field3']:.0f}"
    )

    # Machine Learning Status
    st.subheader("Machine Learning Status")

    if pd.isna(latest["field4"]):
        st.info("ML status unavailable")

    elif latest["field4"] == -1:
        st.warning("Potential Anomaly Detected")

    elif latest["field4"] == 1:
        st.success("Normal Reading")

    else:
        st.info(f"ML status value: {latest['field4']}")

    # Prepare graph data
    df["created_at"] = pd.to_datetime(
        df["created_at"],
        errors="coerce"
    )

    chart_df = (
        df.dropna(subset=["created_at"])
        .set_index("created_at")
        .sort_index()
    )

    # Display sensor graphs
    st.subheader("Live Sensor Graphs")

    st.write("Temperature (°C)")
    st.line_chart(chart_df["field1"].dropna())

    st.write("Humidity (%)")
    st.line_chart(chart_df["field2"].dropna())

    st.write("MQ-135 Raw Values")
    st.line_chart(chart_df["field3"].dropna())

    st.caption(
        f"Latest cloud update: {latest['created_at']}"
    )


except requests.exceptions.RequestException as error:
    st.error(f"Unable to retrieve cloud data: {error}")

except Exception as error:
    st.error(f"Dashboard error: {error}")
