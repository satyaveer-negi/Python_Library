from machine import Pin
from time import sleep

redLed1=Pin(16,Pin.OUT)
redLed2=Pin(17,Pin.OUT)

redLed3=Pin(14,Pin.OUT)
redLed4=Pin(15,Pin.OUT)


while True:
    redLed1.value(0)
    redLed2.value(0)
    redLed3.value(0)
    redLed4.value(0)
    sleep(1)
    redLed1.value(1)
    sleep(1)
    redLed2.value(1)
    sleep(1)
    redLed3.value(1)
    sleep(1)
    redLed4.value(1)
    sleep(1)
