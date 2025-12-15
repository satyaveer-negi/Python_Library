import network
import usocket as socket
import secrets
import time
import machine

greenLED=machine.Pin(14,machine.Pin.OUT)
yellowLED=machine.Pin(15,machine.Pin.OUT)
redLED=machine.Pin(16,machine.Pin.OUT)

wlan =  network.WLAN(network.STA_IF)
wlan.active(True)
wlan.connect(secrets.SSID,secrets.PASSWORD)

while not wlan.isconnected():
    pass

print("Connection Sucessful")
print('Wifi Connected')
print(wlan.ifconfig()[0])

server_socket=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
server_socket.bind((wlan.ifconfig()[0],12345))

print("Server is Up and Listening")

while True:
    print('Waiting for a request from a Client. . . ')
    color,client_address=server_socket.recvfrom(1024)
    color=color.decode()
    print("Client Request:",color)
    print("From Client",client_address)
    
    if(color == "yellow"):
        greenLED.off()
        redLED.off()
        yellowLED.on()
    
    if(color == "red"):
        greenLED.off()
        yellowLED.off()
        redLED.on()
    
    if(color == "green"):    
        redLED.off()
        yellowLED.off()
        greenLED.on()
        
    if(color == "off"):    
        redLED.off()
        yellowLED.off()
        greenLED.off()
    
    data="LED "+color+" executed"
    server_socket.sendto(data.encode(),client_address)
    print(f'Sent data to {client_address}')
    time.sleep(1)
    
