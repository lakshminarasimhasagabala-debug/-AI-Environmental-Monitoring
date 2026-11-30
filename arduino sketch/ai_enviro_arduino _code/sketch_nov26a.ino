

#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>
#include <DHT.h>

// DHT11 configuration
#define DHTPIN 2
#define DHTTYPE DHT11

DHT dht(DHTPIN, DHTTYPE);

// OLED configuration
#define SCREEN_WIDTH 128
#define SCREEN_HEIGHT 64
#define OLED_RESET -1

Adafruit_SSD1306 display(
  SCREEN_WIDTH,
  SCREEN_HEIGHT,
  &Wire,
  OLED_RESET
);

// MQ-135 analog pin
#define MQ135_PIN A0

void setup() {

  Serial.begin(9600);

  dht.begin();

  // Start OLED
  if (!display.begin(
        SSD1306_SWITCHCAPVCC, 0x3C)) {

    Serial.println("OLED not detected");
    while (true);
  }

  display.clearDisplay();
  display.setTextColor(SSD1306_WHITE);
  display.setTextSize(1);

  display.setCursor(10, 15);
  display.println("ENVIRONMENT");
  display.setCursor(25, 30);
  display.println("MONITORING");

  display.display();

  delay(2000);

  // CSV header for Python
  Serial.println(
    "Time_ms,Temperature_C,Humidity_Percent,MQ135_Raw"
  );
}

void loop() {

  // Read DHT11
  float temperature = dht.readTemperature();
  float humidity = dht.readHumidity();

  // Read MQ-135
  int airQuality = analogRead(MQ135_PIN);

  // Update OLED
  display.clearDisplay();

  display.setTextSize(1);
  display.setCursor(0, 0);
  display.println("ENVIRONMENT MONITOR");

  display.drawLine(0, 11, 127, 11, SSD1306_WHITE);

  display.setCursor(0, 17);
  display.print("Temp: ");

  if (isnan(temperature)) {
    display.println("Sensor Error");
  } else {
    display.print(temperature);
    display.println(" C");
  }

  display.setCursor(0, 29);
  display.print("Humidity: ");

  if (isnan(humidity)) {
    display.println("Sensor Error");
  } else {
    display.print(humidity);
    display.println(" %");
  }

  display.setCursor(0, 41);
  display.print("MQ135 Raw: ");
  display.println(airQuality);

  display.setCursor(0, 54);
  display.println("Monitoring Active");

  display.display();

  // Send CSV data to computer
  Serial.print(millis());
  Serial.print(",");

  if (isnan(temperature)) {
    Serial.print("nan");
  } else {
    Serial.print(temperature);
  }

  Serial.print(",");

  if (isnan(humidity)) {
    Serial.print("nan");
  } else {
    Serial.print(humidity);
  }

  Serial.print(",");
  Serial.println(airQuality);

  delay(2000);
}
