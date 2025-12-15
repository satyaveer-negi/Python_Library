from time import *
from threading import Thread
# print('my box is open')
# sleep(5)
# print('my box is closed')

def myBox(delayBox):
    while True:
        print('.................my box is open')
        sleep(delayBox)
        print('............my box is closed')
        sleep(delayBox)
def myLED(delayLED):
    while True:
        print('my LED is on')
        sleep(delayLED)
        print('my LED is off')
        sleep(delayLED)
        
delayBox=5
delayLED=1
boxThread=Thread(target=myBox, args=(delayBox,))
LEDThread=Thread(target=myLED,args=(delayLED,))

boxThread.daemon=True
LEDThread.daemon=True

boxThread.start()
LEDThread.start()

j=0
while True:
    print(j)
    j=j+1
    sleep(0.1)
                