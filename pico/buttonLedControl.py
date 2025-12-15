from machine import PWM,Pin
from time import sleep
buttonPin=10
outPin=14
analogOut=PWM(Pin(outPin))
analogOut.freq(1000)
analogOut.duty_u16(0)
# myButton=Pin(buttonPin,Pin.IN,Pin.PULL_UP)
myButton=Pin(buttonPin,Pin.IN,Pin.PULL_DOWN)

buttonStateOld=1
buttonStateNow=0
pwmVal=int(0)
while True:
    buttonStateNow=myButton.value()
    print(buttonStateNow)
    if buttonStateNow==0 and buttonStateOld==1:
        pwmVal=64000-pwmVal
        print(pwmVal)
        analogOut.duty_u16(pwmVal)
    buttonStateOld=buttonStateNow
    sleep(0.1)