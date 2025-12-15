# import socket
import time
import network
import urequests
# import secrets

wifi=network.WLAN(network.STA_IF)
wifi.active(True)

wifi.connect('TendaSatya','Tankit001#')
# wifi.connect(secrets.SSID,secrets.PASSWORD)

while wifi.isconnected()==False:
    print('Waiting for Connection . . .')
    time.sleep(1)
print('Congratulations You are connected!')

astronauts=urequests.get("http://api.open-notify.org/astros.json").json()

# print(astronauts)
# print(astronauts['people'][1]['name'])

print(len(astronauts['people']))

for person in range(len(astronauts['people'])):
    print(astronauts['people'][person]['name'])
    