import socket
import time

client_socket=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)

server_address=('192.168.0.104',12345)

while True:
    request_message="SENT DATA"
    print("Requesting Server")
    client_socket.sendto(request_message.encode(),server_address)
    data,address= client_socket.recvfrom(1024)
    print("Recieved Data:",data.decode())
    time.sleep(5)