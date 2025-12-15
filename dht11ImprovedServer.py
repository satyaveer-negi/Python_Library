import socket
from time import *
from threading import Thread, Event

serverAddress = ('192.168.0.100',2222)
bufferSize=1024

UDPClient=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
running=True
stop_event = Event()

def myTemp(event):
    while not event.is_set():
#         try:
        event.wait(1.0)
        cmd='TEMP'
        cmdEncoded=cmd.encode('utf-8')
        UDPClient.sendto(cmdEncoded,serverAddress)      
        dhtData,address=UDPClient.recvfrom(bufferSize)
        dhtDataDecoded=dhtData.decode()
        print('MESSAGE FROM SERVER: ', dhtDataDecoded)
#         event.wait(1.0)
#         except KeyboardInterrupt:
#             print('Keyboard Interrupt')
#             stop_event.set()            
        
def myHum(event):
    while not event.is_set():
#         try:
        event.wait(1.0)
        cmd='HUM'
        cmdEncoded=cmd.encode('utf-8')
        UDPClient.sendto(cmdEncoded,serverAddress)     
        dhtData,address=UDPClient.recvfrom(bufferSize)
        dhtDataDecoded=dhtData.decode()
        print('MESSAGE FROM SERVER: ', dhtDataDecoded)
        
#         except KeyboardInterrupt:
#             print('Keyboard Interrupt')
#             stop_event.set()            

tempThread=Thread(target=myTemp,args=(stop_event,))
humThread=Thread(target=myHum,args=(stop_event,))

tempThread.daemon=True
humThread.daemon=True

tempThread.start()
humThread.start()

try:
    while True:
        sleep(1)
except KeyboardInterrupt:
    print('\nKeyboard Interrupt received. Stopping threads...')
    stop_event.set()

# 6. Wait for both threads to finish their current loop and exit
tempThread.join()
humThread.join()

UDPClient.close()
print('Threads successfully stopped. Exiting.')