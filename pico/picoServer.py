import network
import usocket as socket
import secrets
import time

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
    request,client_address=server_socket.recvfrom(1024)
    print("Client Request:",request.decode())
    print("From Client",client_address)
    
    data="255,238,64"
    server_socket.sendto(data.encode(),client_address)
    time.sleep(1)
    