from machine import PWM,Pin
from time import sleep
outPin=14
analogOut=PWM(Pin(outPin))
analogOut.freq(1000)
analogOut.duty_u16(20)
while True:
    myVoltage=float(input('What voltage would you like?'))
    pwmVal=(65550/3.3)*myVoltage
    analogOut.duty_u16(int(pwmVal))
    sleep(0.1)

