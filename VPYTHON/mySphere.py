from vpython import*
import numpy as np
mySphere=sphere(radius=1, color=color.red, opacity=0.5)
while True:
 
    for myLength in np.linspace(1,6,1000):
        rate(100)
        mySphere.radius=myLength
        mySphere.opacity=myLength*0.15
    for myLength in np.linspace(6,1,1000):
        rate(100)
        mySphere.radius=myLength
        mySphere.opacity=myLength*0.15