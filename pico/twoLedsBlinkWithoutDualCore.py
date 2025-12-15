from machine import Pin
import time

greenLedPin=16
redLedPin=17

myRedLED=Pin(redLedPin,Pin.OUT)
myGreenLED=Pin(greenLedPin,Pin.OUT)

redON=2
redOFF=2

greenON=0.5
greenOFF=0.5

redBlinks=2
greenBlinks=8


while True:
    for i in range(0,redBlinks):
        myRedLED.value(1)
        time.sleep(redON)
        myRedLED.value(0)
        time.sleep(redOFF)
        
    for i in range(0,greenBlinks):
        myGreenLED.value(1)
        time.sleep(greenON)        
        myGreenLED.value(0)
        time.sleep(greenOFF)

