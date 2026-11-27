
import csv
from pathlib import Path
from sklearn.ensemble import IsolationForest

# Locate the sensor data file
folder = Path(__file__).resolve().parent
filename = folder / "environment_data.csv"

sensor_data = []

# Read the collected sensor readings
with open(filename, "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        try:
            temperature = float(row["Temperature_C"])
            humidity = float(row["Humidity_Percent"])
            mq135 = float(row["MQ135_Raw"])

            # Ignore invalid temperature readings
            if temperature <= 0:
                continue

            sensor_data.append([
                temperature,
                humidity,
                mq135
            ])

        except (ValueError, KeyError):
            continue

print("Environmental sensor data loaded!")
print("Total valid readings:", len(sensor_data))

# Check whether enough data is available
if len(sensor_data) < 20:
    print("Please collect at least 20 valid sensor readings.")
    raise SystemExit

# Create the Machine Learning model
model = IsolationForest(
    contamination=0.05,
    random_state=42
)

# Train the model
model.fit(sensor_data)

# Detect unusual readings
predictions = model.predict(sensor_data)

print("\nMACHINE LEARNING RESULTS")
print("------------------------")

anomaly_count = 0

# Save the results
output_file = folder / "anomaly_results.csv"

with open(output_file, "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "Temperature_C",
        "Humidity_Percent",
        "MQ135_Raw",
        "ML_Result"
    ])

    for values, prediction in zip(sensor_data, predictions):

        if prediction == -1:
            result = "Potential Anomaly"
            anomaly_count += 1
        else:
            result = "Normal"

        writer.writerow([
            values[0],
            values[1],
            values[2],
            result
        ])

        print(
            f"Temp: {values[0]} C | "
            f"Humidity: {values[1]}% | "
            f"MQ135: {values[2]} | "
            f"Result: {result}"
        )

print("\nMachine Learning completed!")
print("Potential anomalies:", anomaly_count)
print("Results saved to anomaly_results.csv")
