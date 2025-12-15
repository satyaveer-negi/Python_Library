import time
import board  # From adafruit-blinka (provides RPi pin definitions)
import adafruit_dht

# --- Configuration ---
# 1. Set your sensor type
SENSOR_TYPE = adafruit_dht.DHT11 
# SENSOR_TYPE = adafruit_dht.DHT22  # Use this line if you have a DHT22

# 2. Set the GPIO pin you are using (BCM numbering)
# This uses 'board.D_PIN_NUMBER_'
SENSOR_PIN = board.D17  # This is GPIO 4 (physical pin 7)

# --- Initialization ---
# Try to initialize the sensor
# This can fail if the sensor is not connected or wrong pin is used
try:
    dhtDevice = SENSOR_TYPE(SENSOR_PIN)
    print("Sensor initialized. Starting readings...")
except Exception as error:
    print(f"Failed to initialize sensor at pin {SENSOR_PIN}: {error}")
    print("Please check wiring and pin number. Exiting.")
    exit()

# --- Main Loop ---
while True:
    try:
        # Get readings from the sensor
        temperature_c = dhtDevice.temperature
        humidity = dhtDevice.humidity

        # Check if readings are valid (they can be 'None' on a bad read)
        if humidity is not None and temperature_c is not None:
            # Convert to Fahrenheit (optional)
            temperature_f = temperature_c * (9 / 5) + 32
            
            # Print the results
            print(f"Temp: {temperature_c:.1f} C / {temperature_f:.1f} F    Humidity: {humidity:.1f}%")
        else:
            print("Sensor returned None (bad reading). Retrying...")

    except RuntimeError as error:
        # Errors are common with DHT sensors, especially on startup.
        # This is normal, just print the error and continue.
        print(f"Reading failed: {error.args[0]}. Retrying...")
    except Exception as error:
        # Handle other unexpected errors and exit cleanly
        dhtDevice.exit()
        raise error

    # The DHT11 sensor can only be read every 1-2 seconds.
    # Reading it faster will cause errors.
    time.sleep(2.0)