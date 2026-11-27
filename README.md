# AI-Based Environmental Monitoring System

## Project Overview

The AI-Based Environmental Monitoring System is an IoT and Machine Learning project designed to monitor environmental conditions using sensors, a microcontroller, Python, and cloud technology.

The system collects temperature, humidity, and air-quality-related sensor readings. Machine Learning is used to identify unusual patterns in the collected data. The readings and detection results are uploaded to ThingSpeak and displayed through a Streamlit web dashboard.

## Hardware Components

- Arduino UNO
- DHT11 Temperature and Humidity Sensor
- MQ-135 Air Quality Sensor
- OLED Display
- USB connection for serial communication

## Software and Technologies

- Arduino IDE – Microcontroller programming
- Python – Data collection and processing
- NumPy and Pandas – Data handling
- Scikit-learn – Machine Learning
- Isolation Forest – Anomaly detection
- ThingSpeak – IoT cloud platform
- Streamlit – Web dashboard
- Git and GitHub – Version control and project hosting

## Project Features

1. Real-time temperature monitoring.
2. Humidity monitoring.
3. MQ-135 raw sensor reading collection.
4. Machine Learning-based anomaly detection.
5. Cloud data transmission using ThingSpeak.
6. Online dashboard with sensor readings and graphs.
7. Remote environmental data visualization.

## System Architecture

Sensors → Arduino UNO → Serial Communication → Python → Machine Learning → ThingSpeak Cloud → Streamlit Dashboard

## Machine Learning

The project uses the Isolation Forest algorithm from Scikit-learn to identify unusual patterns in the collected sensor readings.

The model produces:
- Normal Reading (1)
- Potential Anomaly (-1)

These are experimental anomaly indicators and should not be interpreted as calibrated pollution or safety measurements.

## Project Files

- `environment_monitor.py` – Python sensor data collection
- `visualize_data.py` – Sensor data visualization
- `ml_anomaly_detection.py` – Machine Learning anomaly detection
- `ml_anomaly_visualization.py` – Anomaly visualization
- `cloud_upload.py` – Cloud data upload and ML processing
- `live_ai_dashboard.py` – Local Streamlit dashboard
- `online_dashboard.py` – Online Streamlit dashboard
- `requirements.txt` – Python dependencies

## Installation

Install the required Python packages:

```bash
pip install -r requirements.txt
```

Configure your ThingSpeak API keys securely using environment variables and Streamlit Secrets.

Run the cloud uploader:

```bash
python cloud_upload.py
```

Run the local dashboard:

```bash
streamlit run live_ai_dashboard.py
```

## Future Improvements

- ESP32 and STM32 integration
- Advanced Machine Learning models
- TinyML-based edge intelligence
- Additional environmental sensors
- Automated alerts and notifications

## Applications

- Smart cities
- Environmental monitoring
- Indoor air-quality observation
- IoT-based monitoring systems
- Industrial environmental monitoring

## Author

Developed as a practical project integrating Embedded Systems, IoT, Python, and Artificial Intelligence / Machine Learning.