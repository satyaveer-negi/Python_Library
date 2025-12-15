import time
from machine import Pin
import rp2

@rp2.asm_pio(out_init=(rp2.PIO.OUT_LOW,)*4,out_shiftdir=rp2.PIO.SHIFT_RIGHT)

def bin_counter():
    wrap_target()
    set(x,0b1111)
    label('bitLoop')    
    wait(0,pin,0)
    nop() [31]
    nop() [31]
    wait(1,pin,0)
    nop() [31]
    nop() [31]    
#     mov(x,invert(x))
    mov(pins,invert(x))
    jmp(x_dec,'bitLoop')
    wrap()
    
sm0=rp2.StateMachine(0,bin_counter,in_base=Pin(10,Pin.IN,Pin.PULL_UP),freq=2000,out_base=Pin(14))
sm0.active(1)

# sm0.active(0)