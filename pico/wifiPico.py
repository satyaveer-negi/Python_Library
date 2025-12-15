import socket
import time
import network
# import secrets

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
    message,address=UDPServer.recvfrom(bufferSize)
    messageDecoded=message.decode('utf-8')
    print('RECIEVED:',messageDecoded, ' FROM',address[0])
    dataString='Recieved Your Command: '+messageDecoded
    dataStringEncoded=dataString.encode()
    UDPServer.sendto(dataStringEncoded,address)
    