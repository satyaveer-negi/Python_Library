import time
from machine import Pin
import rp2

@rp2.asm_pio(out_init=(rp2.PIO.OUT_LOW,)*4,out_shiftdir=rp2.PIO.SHIFT_RIGHT)

def pioProg():
    wrap_target()
    set(y,0b1111)[31]
    label('bitLoop')
    mov(pins,x)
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
    
    jmp(y_dec,'bitLoop')[31]
    wrap()
sm0 = rp2.StateMachine(0,pioProg,freq=2000,out_base=Pin(14))
sm0.active(1)

# while True:
#     x=int(input('Enter your Number: '))
#     print('Your Number is: ',x)
#     sm0.put(x)
#     x=sm0.get()
#     print('Your number Doubled is: ',x)