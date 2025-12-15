from machine import Pin
import time
myLED=Pin('LED',Pin.OUT)
while True:
    myLED.value(1)
    time.sleep(.01)
    myLED.value(0)
    time.sleep(2)