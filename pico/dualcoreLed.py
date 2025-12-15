from machine import Pin
import time
import _thread

greenLedPin=16
redLedPin=17

myRedLED=Pin(redLedPin,Pin.OUT)
myGreenLED=Pin(greenLedPin,Pin.OUT)

redON=2
redOFF=2

greenON=0.5
greenOFF=0.5

running=True

# redBlinks=2
# greenBlinks=8

def othCore(redON,redOFF):
    while running:
        myRedLED.value(1)
        time.sleep(redON)
        myRedLED.value(0)
        time.sleep(redOFF)

def greenBlink(greenON,greenOFF):
    while running:
        myGreenLED.value(1)
        time.sleep(greenON)        
        myGreenLED.value(0)
        time.sleep(greenOFF) 

try:
    _thread.start_new_thread(othCore,(redON,redOFF))
    time.sleep(0.01)    

    greenBlink(greenON,greenOFF)

except KeyboardInterrupt:
    print('Keyboard Interrupt')
    running=False
    myRedLED.value(0)
    myGreenLED.value(0)
    time.sleep(0.1)
    