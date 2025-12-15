#monitoring two buttons in PIO machine

import time
from machine import Pin
import rp2
@rp2.asm_pio(out_init=(rp2.PIO.OUT_LOW,)*4,out_shiftdir=rp2.PIO.SHIFT_RIGHT)

def binCount():
    set(y,0b1111)
    wrap_target()
    label('readAgain')
    mov(isr,null)   
    in_(pins,2)
    nop() [31]
    nop() [31]
    mov(x,isr)
    nop() [31]
    jmp(not_x,'readAgain')
    
    mov(osr,y)
    set(y,0b0001)
    jmp(x_not_y,'checkGreen')    
    mov(y,osr)    
    jmp(y_dec,'nxt')
    label('nxt')
    wait(0,pin,0)
   
    mov(pins,invert(y))
    
    jmp('readAgain')
    
    label('checkGreen')
#     wait(1,pin,1)
    set(y,0b0010)
    jmp(x_not_y,'readAgain')
    set(y,0b1111)
    mov(pins,invert(y))    
    
    wrap()
    
    

pin11=Pin(11,Pin.IN,Pin.PULL_DOWN)
sm0=rp2.StateMachine(0,binCount,in_base=Pin(10,Pin.IN,Pin.PULL_DOWN),freq=2000,out_base=Pin(14))
sm0.active(1)


