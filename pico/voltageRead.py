import machine
from time import sleep
potPin = 28
myPot=machine.ADC(potPin)
while True:
    potVal=myPot.read_u16()
    potVal=potVal*3.3/65535
    print(potVal)
    sleep(0.5)
    