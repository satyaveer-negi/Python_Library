
from vpython import *
from time import *

sphereRadius=0.75
wallThickness=0.1
roomWidth=20
roomDepth=10
roomHeight=5
floorbox=box(pos=vector(0, -roomHeight/2.0, 0),color=color.white,size=vector(roomWidth,wallThickness,roomDepth))
sleep(1)
ceiling=box(pos=vector(0, roomHeight/2.0, 0),color=color.white,size=vector(roomWidth,wallThickness,roomDepth))
sleep(1)

leftwall=box(pos=vector(-roomWidth/2.0, 0, 0),color=color.white,size=vector(wallThickness,roomHeight,roomDepth))
sleep(1)

rightwall=box(pos=vector(roomWidth/2.0, 0, 0),color=color.white,size=vector(wallThickness,roomHeight,roomDepth))
sleep(1)

backwall=box(pos=vector(0, 0, -roomDepth/2.0),color=color.white,size=vector(roomWidth,roomHeight,wallThickness))
sleep(1)


marbel=sphere(color=color.red,radius=sphereRadius)
deltaX=0.1
deltaY=0.1
deltaZ=0.1

xpos=0
ypos=0
zpos=0
while True:
    rate(10)
    xpos=xpos+deltaX
    if xpos>(roomWidth-wallThickness)/2.0-sphereRadius or xpos<-(roomWidth-wallThickness)/2.0+sphereRadius:
        deltaX=deltaX*-1
    ypos=ypos+deltaY
    if ypos>(roomHeight-wallThickness)/2.0-sphereRadius or ypos<-(roomHeight-wallThickness)/2.0+sphereRadius:
        deltaY=deltaY*-1
    zpos=zpos+deltaZ
    if zpos>(roomDepth-wallThickness)/2.0-sphereRadius or zpos<-(roomDepth-wallThickness)/2.0+sphereRadius:
        deltaZ=deltaZ*-1
    marbel.pos=vector(xpos ,ypos,zpos)