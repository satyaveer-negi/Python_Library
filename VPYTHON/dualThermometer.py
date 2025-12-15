from vpython import *
myCylinderOrange=cylinder(radius=1, color=color.orange,pos=vector(0,2,0),length=6)
myCylinderCyan=cylinder(radius=1, color=color.cyan,pos=vector(0,-2,0),length=6)

myCylOrangeLength=1
myCylCyanLength=1
myCylOrangeDelta=0.1
myCylCyanDelta=0.2
while True:
    myCylOrangeLength=myCylOrangeLength+myCylOrangeDelta
    myCylCyanLength=myCylCyanLength+myCylCyanDelta
    myCylinderOrange.length=myCylOrangeLength
    rate(10)
    myCylinderCyan.length=myCylCyanLength
    rate(10)
    if myCylCyanLength>=6 or myCylCyanLength<=0.2 :
        myCylCyanDelta=myCylCyanDelta*-1
    
    if myCylOrangeLength>=6 or myCylOrangeLength<=0.2 :
      myCylOrangeDelta=myCylOrangeDelta*-1
    