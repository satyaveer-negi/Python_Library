import socket
import time

client_socket=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)

server_address=('192.168.0.104',12345)

while True:    
    myColor=input("Please input your Color(RED/GREEN/YELLOW):")
    myColor=myColor.lower()
    client_socket.sendto(myColor.encode(),server_address)
    data,address= client_socket.recvfrom(1024)
    print("Recieved Data:",data.decode())
    time.sleep(5)