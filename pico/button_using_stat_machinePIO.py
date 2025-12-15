import time
from machine import Pin
import rp2

@rp2.asm_pio(out_init=(rp2.PIO.OUT_LOW,)*4,out_shiftdir=rp2.PIO.SHIFT_RIGHT)

def wait_pin_low():
    set(x,0b1111)
    wrap_target()
#     wait(polarity,src,index)
#     Polarity ...   waiting to see a 0 or a 1
#     looking at src for Polarity gpio, pin, irq
    wait(1,pin,0)
    nop() [31]
    nop() [31]
#     nop() [31]
#     nop() [31]    
    mov(x,invert(x))
    mov(pins,x)
    wrap()
    
sm0=rp2.StateMachine(0,wait_pin_low,in_base=Pin(10,Pin.IN,Pin.PULL_DOWN),freq=2000,out_base=Pin(14))
sm0.active(1)

# sm0.active(0)