from machine import Pin
import utime as time
from dht import DHT11
import socket
# import time
import network

dataPin=28

myPin=Pin(dataPin,Pin.OUT,Pin.PULL_DOWN)

sensor=DHT11(myPin)
print('My Sensor Data')

wifi=network.WLAN(network.STA_IF)
wifi.active(True)

wifi.connect('TendaSatya','Tankit001#')
# wifi.connect(secrets.SSID,secrets.PASSWORD)

while wifi.isconnected()==False:
    print('Waiting for Connection . . .')
    time.sleep(1)
    
wifiInfo=wifi.ifconfig()
print(wifiInfo)
ServerIP=wifiInfo[0]
ServerPort=2222

bufferSize=1024
UDPServer=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
UDPServer.bind((ServerIP,ServerPort))
print('UDP Server is Up and Waiting')

while True:
    sensor.measure()
    tempC=sensor.temperature()
    hum=sensor.humidity()
    print("\r",'Temp=',tempC,chr(176)+'C', ' Humidity=',hum,'%',end='')
    time.sleep(1)
    message,address=UDPServer.recvfrom(bufferSize)
    messageDecoded=message.decode('utf-8')
    print('RECIEVED:',messageDecoded, ' FROM',address[0])
#     dataString='Recieved Your Command: '+messageDecoded
#     dataStringEncoded=dataString.encode()
#     UDPServer.sendto(dataStringEncoded,address)
    if messageDecoded=='TEMP':
        dataDht=str(tempC).encode()
        print(dataDht)
        UDPServer.sendto(dataDht,address)
        
    if messageDecoded=='HUM':
        dataDht=str(hum).encode()
        print(dataDht) 
        UDPServer.sendto(dataDht,address)
        
    if messageDecoded!='TEMP' and messageDecoded!='HUM':
        message='Bad Command'
        dataDht=message.encode()
        print(dataDht) 
        UDPServer.sendto(dataDht,address)

    