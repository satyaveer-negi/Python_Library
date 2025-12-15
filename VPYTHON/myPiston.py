from vpython import*
import numpy as np
Piston1=cylinder(radius=1, length=3,color=color.red, opacity=0.5)
while True:
    # for myLength in range(1,6,1):
    #     rate(5)
    #     Piston1.length=myLength
    # for myLength in range(6,1,-1):
    #     rate(5)
    #     Piston1.length=myLength
    for myLength in np.linspace(1,6,1000):
        rate(100)
        Piston1.length=myLength
        Piston1.opacity=myLength*0.15
    for myLength in np.linspace(6,1,1000):
        rate(100)
        Piston1.length=myLength
        Piston1.opacity=myLength*0.15