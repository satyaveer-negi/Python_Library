import socket
import time

serverAddress=('192.168.0.101',2222)
bufferSize=1024
UDPClient=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
while True:
    cmd='GO'
    cmd=cmd.encode('utf-8')
    UDPClient.sendto(cmd,serverAddress)
    data,address=UDPClient.recvfrom(bufferSize)
    data=data.decode('utf-8')
    dataArray=data.split(':')
    if len(dataArray)==1:
        print('No Data')
    if len(dataArray)==2:
        print('Temperature: ',dataArray[0],'Humidity: ',dataArray[1])
    time.sleep(1)        
       
        