import time
import board
import adafruit_dht
import csv

dht_device = adafruit_dht.DHT11(board.D17)
start_time = time.time()
duration = 600
with open("dht11_readings_outside.csv", mode="w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Timestamp", "Temp_C", "Humidity_%"])

    while time.time() - start_time < duration:
        try:
            temp = dht_device.temperature
            humidity = dht_device.humidity
            if temp is not None and humidity is not None:
                print(f"Temp: {temp:.1f}C Hum: {humidity:.1f}%")
                writer.writerow([f"{time.strftime("%Y-%m-%d %H:%M:%S")}", f"{temp:.1f}", f"{humidity:.1f}"])
        except RuntimeError as e:
            print(f"Sensor error: {e}")
        time.sleep(2)
