import rp2
import time
from machine import Pin
@rp2.asm_pio(out_init=(rp2.PIO.OUT_LOW,)*4,out_shiftdir=rp2.PIO.SHIFT_RIGHT)
def pioProg():
    wrap_target()
    set(x,0b1111)
    label('bitLoop')
    mov(pins,invert(x))[31]
    nop()[31]
    nop()[31]
    nop()[31]
    nop()[31]
    nop()[31]
    nop()[31]
    nop()[31]
    nop()[31]
    nop()[31]
    nop()[31]
    nop()[31]
    nop()[31]
    nop()[31]
    nop()[31]
    nop()[31]
    nop()[31]
    
    jmp(x_dec,'bitLoop')[31]
    wrap()
sm0=rp2.StateMachine(0,pioProg,freq=2000,out_base=Pin(14))
sm0.active(1)