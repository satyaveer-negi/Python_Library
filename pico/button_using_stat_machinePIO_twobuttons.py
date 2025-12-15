#monitoring two buttons in PIO machine

import time
from machine import Pin
import rp2
@rp2.asm_pio(out_init=(rp2.PIO.OUT_LOW,)*4,out_shiftdir=rp2.PIO.SHIFT_RIGHT)

def buttonWatch():
    wrap_target()
#     set(x,0b1111)
    label('readAgain')
    mov(isr,null)    
    in_(pins,2)
    nop() [31]
    nop() [31]
    mov(x,isr)    
    jmp(not_x,'readAgain')
    set(y,0b0001)
#     print('now reading y')
    jmp(x_not_y,'checkGreen')
    set(y,0b0101)
    mov(pins,y)
    label('checkGreen')
    set(y,0b0010)
    jmp(x_not_y,'readAgain')
    set(x,0b1010)
    mov(pins,x)
    wrap()
    
#     wrap()
#     wait(0,pin,0)
#     nop() [31]
#     nop() [31]
#     nop() [31]
#     nop() [31]
#     wait(1,pin,0)
#     nop() [31]
#     nop() [31]
#     nop() [31]
#     nop() [31]
# #     mov(x,invert(x))
#     mov(pins,invert(x))
#     jmp(x_dec,'readAgain')
#     wrap()

pin11=Pin(11,Pin.IN,Pin.PULL_DOWN)
sm0=rp2.StateMachine(0,buttonWatch,in_base=Pin(10,Pin.IN,Pin.PULL_DOWN),freq=2000,out_base=Pin(14))
sm0.active(1)

