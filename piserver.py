import socket
msgFromClient='Howdy Server, from Your Client'
bytesToSend=msgFromClient.encode('utf-8')
#serverAddress=('192.168.0.101',2222)
serverAddress=('10.25.98.171',2222)
bufferSize=1024
UDPClient=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
UDPClient.sendto(bytesToSend,serverAddress)
print('recieving data')
data,address=UDPClient.recvfrom(bufferSize)
print('recieving data in progress')
data=data.decode('utf-8')
print('Data from Server',data)
print('Server IP Address: ',address[0])
print('Server Port: ',address[1])
