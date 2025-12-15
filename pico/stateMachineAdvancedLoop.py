import time
from machine import Pin
import rp2

@rp2.asm_pio(out_init=(rp2.PIO.OUT_LOW,)*4,out_shiftdir=rp2.PIO.SHIFT_RIGHT)
# @rp2.asm_pio(set_init=(rp2.PIO.OUT_LOW,)*4)

# set starting pin
#instantiate the state machine

def pioProg():
    wrap_target()
    
    set(x,0b1110)[31]
    mov(pins,x)	 [31]
    nop()		 [31]
    nop()		 [31]
    nop()		 [31]
    nop()		 [31]
    nop()		 [31]
    nop()		 [31]
    nop()		 [31]
    nop()		 [31]
    nop()		 [31]
    nop()		 [31]
    nop()		 [31]
    nop()		 [31]
    nop()		 [31]
    nop()		 [31]
   
    
    set(x,0b0001)[31]
    mov(pins,x)	 [31]
    nop()		 [31]
    nop()		 [31]
    nop()		 [31]
    nop()		 [31]
    nop()		 [31]
    nop()		 [31]
    nop()		 [31]
    nop()		 [31]
    nop()		 [31]
    nop()		 [31]
    nop()		 [31]
    nop()		 [31]
    nop()		 [31]
    nop()		 [31]
        
    wrap()     

sm0 = rp2.StateMachine(0,pioProg,freq=2000,out_base=Pin(14))
sm0.active(1)

