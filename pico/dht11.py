from machine import Pin
import utime as time
from dht import DHT11

dataPin=28

myPin=Pin(dataPin,Pin.OUT,Pin.PULL_DOWN)

sensor=DHT11(myPin)
print('My Sensor Data')
while True:
    sensor.measure()
    tempC=sensor.temperature()
    hum=sensor.humidity()
    print("\r",'Temp=',tempC,chr(176)+'C', ' Humidity=',hum,'%',end='')
    time.sleep(1)