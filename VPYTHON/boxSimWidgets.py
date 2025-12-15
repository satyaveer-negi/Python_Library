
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


marble=sphere(color=color.red,radius=sphereRadius)
deltaX=0.05
deltaY=0.05
deltaZ=0.05

xpos=0
ypos=0
zpos=0

run=0

def ballColorGreen(x):
    marble.color=color.green
button(bind=ballColorGreen,text="Green", color=color.black, background=color.green)
    
def ballColorRed(x):  
    marble.color=color.red  
button(bind=ballColorRed,text="Red", color=color.black, background=color.red)
    
    
def ballColorBlue(x):  
    marble.color=color.blue  
button(bind=ballColorBlue,text="Blue", color=color.black, background=color.blue)

scene.append_to_caption("\n\n")
def ballOpacity(x):
    op=x.value
    marble.opacity=op
    
slider(bind=ballOpacity,vertical=False, min=0,max=1,value=1,text='Opacity of Ball')

def runRadio(x):
    print(x.checked)
    global run
    if x.checked==True:
        run=1
    if x.checked==False:
        run=0
    # return run
radio(bind=runRadio,text='Run')

def bigBall(x):
    print(x.checked)
    global sphereRadius
    if x.checked==True:
        sphereRadius=sphereRadius*2
        marble.radius=sphereRadius
    if x.checked==False:
        sphereRadius=sphereRadius/2
        marble.radius=sphereRadius

radio(bind=bigBall,text='ballSize')



    
while True:
    rate(100)
    xpos=xpos+deltaX*run
    if xpos>=(roomWidth-wallThickness)/2.0-sphereRadius or xpos<=-(roomWidth-wallThickness)/2.0+sphereRadius:
        deltaX=deltaX*-1
    ypos=ypos+deltaY*run
    if ypos>=(roomHeight-wallThickness)/2.0-sphereRadius or ypos<=-(roomHeight-wallThickness)/2.0+sphereRadius:
        deltaY=deltaY*-1
    zpos=zpos+deltaZ*run
    if zpos>=(roomDepth-wallThickness)/2.0-sphereRadius or zpos<=-(roomDepth-wallThickness)/2.0+sphereRadius:
        deltaZ=deltaZ*-1
    marble.pos=vector(xpos ,ypos,zpos)