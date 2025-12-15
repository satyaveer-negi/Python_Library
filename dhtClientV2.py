import socket
import time
serverAddress=('192.168.0.101',2222)
bufferSize=1024

UDPClient=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)

while True:
    cmd=input('What is your Command (TEMP or HUM):')
    cmd=cmd.encode('utf-8')
    UDPClient.sendto(cmd,serverAddress)
    data,address=UDPClient.recvfrom(bufferSize)
    data=data.decode('utf-8')
    dataArray=data.split(':')
    if dataArray[0]=='TEMP':
        print('Temperature: ',dataArray[1])
    
    if dataArray[0]=='HUM':
        print('Humidity: ',dataArray[1])
        
    if dataArray[0]!='TEMP' and dataArray[0]!='HUM':
        print('Invalid Response',dataArray[1])
        