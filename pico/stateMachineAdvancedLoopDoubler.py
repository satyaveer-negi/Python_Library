import time
from machine import Pin
import rp2

@rp2.asm_pio(out_init=(rp2.PIO.OUT_LOW,)*4,out_shiftdir=rp2.PIO.SHIFT_RIGHT)
# @rp2.asm_pio(set_init=(rp2.PIO.OUT_LOW,)*4)

# set starting pin
#instantiate the state machine

def pioProg():
    wrap_target()
    pull()
    set(y,0b0000)
    mov(x,osr)
    mov(isr,x)
    in_(y,1)
    mov(pins,isr)
    push()
    wrap()

sm0 = rp2.StateMachine(0,pioProg,freq=2000,out_base=Pin(14))
sm0.active(1)

while True:
    x=int(input('Enter your Number: '))
    print('Your Number is: ',x)
    sm0.put(x)
    x=sm0.get()
    print('Your number Doubled is: ',x)
