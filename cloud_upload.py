

import serial
import requests
import time
from collections import deque
from sklearn.ensemble import IsolationForest

# ThingSpeak settings
# ThingSpeak settings
import os

WRITE_API_KEY = os.getenv("THINGSPEAK_WRITE_API_KEY")

if not WRITE_API_KEY:
    raise ValueError("ThingSpeak Write API Key is not configured.")

THINGSPEAK_URL = "https://api.thingspeak.com/update"

# Arduino settings
SERIAL_PORT = "COM8"  # Change if your Arduino uses another port
BAUD_RATE = 9600

# Machine Learning settings
readings = deque(maxlen=100)
model = IsolationForest(
    contamination=0.05,
    random_state=42
)

last_upload = 0
UPLOAD_INTERVAL = 16  # ThingSpeak free limit: 15 seconds

print("Connecting to Arduino...")

try:
    arduino = serial.Serial(
        SERIAL_PORT,
        BAUD_RATE,
        timeout=2
    )

    time.sleep(2)
    print("Arduino connected!")
    print("Starting cloud monitoring...")

    while True:
        line = arduino.readline().decode(
            "utf-8",
            errors="replace"
        ).strip()

        if not line:
            continue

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
                temperature,
                humidity,
                mq135
            ])

            print(
                f"Temperature: {temperature:.1f} C | "
                f"Humidity: {humidity:.1f}% | "
                f"MQ135: {mq135}"
            )

            if time.time() - last_upload >= UPLOAD_INTERVAL:

                ml_status = 1

                if len(readings) >= 20:
                    model.fit(list(readings))
                    prediction = model.predict([
                        [temperature, humidity, mq135]
                    ])

                    ml_status = int(prediction[0])

                data = {
                    "api_key": WRITE_API_KEY,
                    "field1": temperature,
                    "field2": humidity,
                    "field3": mq135,
                    "field4": ml_status
                }

                response = requests.get(
                    THINGSPEAK_URL,
                    params=data,
                    timeout=10
                )

                if response.status_code == 200:
                    if response.text.strip() != "0":
                        print(
                            "Cloud upload successful! "
                            "Entry ID:", response.text
                        )
                        print(
                            "ML Status:",
                            "Normal" if ml_status == 1
                            else "Potential Anomaly"
                        )
                        last_upload = time.time()
                    else:
                        print(
                            "Upload rejected. Check API key "
                            "or ThingSpeak update interval."
                        )
                else:
                    print("HTTP Error:", response.status_code)

        except ValueError:
            continue

except serial.SerialException as error:
    print("Arduino connection error:", error)

except KeyboardInterrupt:
    print("\nMonitoring stopped by user.")

except requests.exceptions.RequestException as error:
    print("Cloud connection error:", error)

finally:
    if "arduino" in locals() and arduino.is_open:
        arduino.close()
        print("Arduino connection closed.")
