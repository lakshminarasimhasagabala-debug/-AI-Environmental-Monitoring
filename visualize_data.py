
import csv
import matplotlib.pyplot as plt

temperatures = []
humidities = []
mq135_values = []

with open("environment_data.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        try:
            temp = float(row["Temperature_C"])
            humidity = float(row["Humidity_Percent"])
            mq = int(row["MQ135_Raw"])

            # Ignore invalid startup temperature readings
            if temp <= 0:
                continue

            temperatures.append(temp)
            humidities.append(humidity)
            mq135_values.append(mq)

        except (ValueError, KeyError):
            continue

print("Sensor data loaded!")
print("Total valid readings:", len(temperatures))

fig, axes = plt.subplots(3, 1, figsize=(10, 9))

axes[0].plot(temperatures, marker="o")
axes[0].set_title("Temperature Monitoring")
axes[0].set_ylabel("Temperature (C)")
axes[0].grid(True)

axes[1].plot(humidities, marker="o")
axes[1].set_title("Humidity Monitoring")
axes[1].set_ylabel("Humidity (%)")
axes[1].grid(True)

axes[2].plot(mq135_values, marker="o")
axes[2].set_title("MQ135 Sensor Monitoring")
axes[2].set_ylabel("Raw ADC Value")
axes[2].set_xlabel("Reading Number")
axes[2].grid(True)

plt.tight_layout()
plt.show()
