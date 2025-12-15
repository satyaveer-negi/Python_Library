
from vpython import *
from time import *

# ball=sphere(color=color.red)
# myBox=box(color=color.red,length=12,width=1, height=0.2)
# myTube=cylinder(color=color.red,length=1,radius=1)

# mycylinder=cylinder(color=color.red,length=12,width=1, height=0.2)
# sleep(5)
# ball.color=color.blue
floorbox=box(pos=vector(0, -5, 0),color=color.white,length=10, height=0.1,width=10)
sleep(1)
ceiling=box(pos=vector(0, 5, 0),color=color.white,length=10, height=0.1,width=10)
sleep(1)

leftwall=box(pos=vector(-5, 0, 0),color=color.white,length=0.1, height=10,width=10)
sleep(1)

rightwall=box(pos=vector(5, 0, 0),color=color.white,length=0.1, height=10,width=10)
sleep(1)

backwall=box(pos=vector(0, 0, -5),color=color.white,length=10, height=10,width=0.1)
sleep(1)

# frontwall=box(pos=vector(0, 0, 5),color=color.white,length=10, height=10,width=0.1)
# sleep(5)

# frontdoor=box(pos=vector(-2, -1, 5),color=color.blue,length=4, height=8,width=0.1)
# sleep(5)
marbel=sphere(color=color.red,radius=0.75)
deltaX=0.1
xpos=0
while True:
    rate(10)
    xpos=xpos+deltaX
    if xpos>5-0.75-0.1 or xpos<-5+0.75+0.1:
        deltaX=deltaX*-1
    marbel.pos=vector(xpos ,0,0)