import time
from machine import Pin
import rp2

@rp2.asm_pio(out_init=(rp2.PIO.OUT_LOW,)*4,out_shiftdir=rp2.PIO.SHIFT_RIGHT)
# @rp2.asm_pio(set_init=(rp2.PIO.OUT_LOW,)*4)

# set starting pin
#instantiate the state machine

def pioProg():
    set(x,0b0001)
    mov(osr,x)
    wrap_target()    
    mov(pins,x)
    wrap()
     

sm0 = rp2.StateMachine(0,pioProg,freq=2000,out_base=Pin(14))

for i in range(11):
    time.sleep(0.5)
    print(i)

sm0.active(1)
time.sleep(2)
sm0.active(0)