
import serial
import csv
import time
from datetime import datetime

# Change COM port to your Arduino port
SERIAL_PORT = "COM8"
BAUD_RATE = 9600

filename = "environment_data.csv"

try:
    arduino = serial.Serial(
        SERIAL_PORT,
        BAUD_RATE,
        timeout=2
    )

    time.sleep(2)

    print("Environmental Monitoring Started")
    print("Collecting sensor data...")

    with open(filename, "a", newline="") as file:

        writer = csv.writer(file)

        if file.tell() == 0:
            writer.writerow([
                "Date_Time",
                "Time_ms",
                "Temperature_C",
                "Humidity_Percent",
                "MQ135_Raw"
            ])

        while True:

            line = arduino.readline().decode(
                "utf-8", errors="replace"
            ).strip()

            if not line:
                continue

            values = line.split(",")

            if len(values) != 4:
                continue

            if values[0] == "Time_ms":
                continue

            try:
                time_ms = int(values[0])
                temperature = float(values[1])
                humidity = float(values[2])
                mq135 = int(values[3])

                current_time = datetime.now().strftime(
                    "%Y-%m-%d %H:%M:%S"
                )

                writer.writerow([
                    current_time,
                    time_ms,
                    temperature,
                    humidity,
                    mq135
                ])

                file.flush()

                print(
                    f"Temperature: {temperature} C | "
                    f"Humidity: {humidity}% | "
                    f"MQ135: {mq135}"
                )

            except ValueError:
                continue

except serial.SerialException as error:
    print("Serial connection error:", error)

except KeyboardInterrupt:
    print("\nMonitoring stopped.")

finally:
    if 'arduino' in locals() and arduino.is_open:
        arduino.close()
