from machine import PWM,Pin
from time import sleep
buttonPin=11
outPin=14
analogOut=PWM(Pin(outPin))
analogOut.freq(1000)
analogOut.duty_u16(0)
myButton=Pin(buttonPin,Pin.IN,Pin.PULL_UP)
while True:
    buttonState=myButton.value()
    print(buttonState)
    if buttonState==0:
        pwmVal=4000
        analogOut.duty_u16(int(pwmVal))
    if buttonState==1:
        pwmVal=0
        analogOut.duty_u16(int(pwmVal))
    sleep(0.1)
