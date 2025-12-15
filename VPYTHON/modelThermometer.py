from vpython import *
import numpy as np
innerBulbRadius=1.25
outerBulbRadius=1.5
innerCylinderRadius=0.75
outerCylinderRadius=0.8
thermometerLength= 5
innerglassBulb=sphere(radius=innerBulbRadius,color=color.red,opacity=0.3)
innerglassCylinder=cylinder(radius=innerCylinderRadius,length=thermometerLength,color=color.red,opacity=0.3,pos=vector(1,0,0))
outerglassbulb=sphere(radius=outerBulbRadius,color=color.white,opacity=0.2)
outerglassCylinder=cylinder(radius=outerCylinderRadius,length=thermometerLength,color=color.white,opacity=0.2,pos=vector(1,0,0))
# indicatorCylinder1=cylinder(radius=0.7,length=0.8,color=color.green,opacity=0.2,pos=vector(2,0,0))
# indicatorCylinder2=cylinder(radius=0.7,length=0.8,color=color.green,opacity=0.2,pos=vector(3,0,0))
# indicatorCylinder3=cylinder(radius=0.7,length=0.8,color=color.green,opacity=0.2,pos=vector(4,0,0))
# indicatorCylinder4=cylinder(radius=0.7,length=1,color=color.red,opacity=0.2,pos=vector(1,0,0))
for tick in np.linspace(1,6,15):
    box(size=vector(0.1,.5,.5),pos=vector(tick,0,0.5),color=color.green)
while True:
    for myLength in np.linspace(1,thermometerLength,1000):
        rate(100)
        innerglassCylinder.length=myLength
    for myLength in np.linspace(thermometerLength,1,1000):
        rate(100)
        innerglassCylinder.length=myLength
       