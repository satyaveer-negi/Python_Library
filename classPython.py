class Rectangle:
    def __init__(self,c,L,w):
        self.color=c
        self.length=L
        self.width=w
    def areaC(self):
        self.area=self.length*self.width
        return self.area
    def peri(self):
        self.perimeter=2*(self.length+self.width)
        return self.perimeter
    def volume(self,h):
        self.vol=self.length*self.width*h
        return self.vol
    

color = 'blue'
length=20
width=4.5
myRect1 = Rectangle('red',2,1)
print(myRect1.color)
print(myRect1.areaC())
print(myRect1.peri())
myRect2 = Rectangle(color,length,width)
print(myRect2.color)
print(myRect2.areaC())
print(myRect2.peri())
print(myRect2.volume(3))