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
    mov(x,osr)
    mov(isr,x)
    mov(pins,x)
    push()
    wrap()
     

sm0 = rp2.StateMachine(0,pioProg,freq=2000,out_base=Pin(14))
sm0.active(1)
for i in range(16):
    sm0.put(i)
    a=sm0.get()
    print(a)
    
    time.sleep(1)
    


time.sleep(2)
sm0.active(0)
