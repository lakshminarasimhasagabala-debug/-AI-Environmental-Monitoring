
import csv
import matplotlib.pyplot as plt

normal = []
anomalies = []

with open("anomaly_results.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        temp = float(row["Temperature_C"])
        humidity = float(row["Humidity_Percent"])
        mq = float(row["MQ135_Raw"])

        if row["ML_Result"] == "Normal":
            normal.append((temp, humidity, mq))
        else:
            anomalies.append((temp, humidity, mq))

# Plot MQ-135 readings
plt.figure(figsize=(10, 5))

plt.scatter(
    range(len(normal)),
    [x[2] for x in normal],
    label="Normal",
    marker="o"
)

plt.scatter(
    range(len(normal), len(normal) + len(anomalies)),
    [x[2] for x in anomalies],
    label="Potential Anomaly",
    marker="x"
)

plt.title("ML-Based Anomaly Detection")
plt.xlabel("Reading Number")
plt.ylabel("MQ135 Raw Value")
plt.legend()
plt.grid(True)

plt.show()

print("Normal readings:", len(normal))
print("Potential anomalies:", len(anomalies))
