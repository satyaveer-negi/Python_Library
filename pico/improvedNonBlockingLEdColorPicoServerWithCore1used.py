import network
import usocket as socket
import secrets
import time
import machine
import uasyncio as asyncio
import _thread  # 1. Import the thread library

# --- Pin Setup ---
greenLED = machine.Pin(14, machine.Pin.OUT)
yellowLED = machine.Pin(15, machine.Pin.OUT)
redLED = machine.Pin(16, machine.Pin.OUT)

# This is the Pico W's onboard LED
onboard_led = machine.Pin('LED', machine.Pin.OUT)

# --- Wi-Fi Connection ---
wlan = network.WLAN(network.STA_IF)
wlan.active(True)
wlan.connect(secrets.SSID, secrets.PASSWORD)

print("Connecting to Wi-Fi...")
while not wlan.isconnected():
    pass

print("Connection Successful")
print('Wifi Connected')
print(wlan.ifconfig()[0])

# --- Setup UDP Server Socket (for Core 0) ---
server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_socket.bind((wlan.ifconfig()[0], 12345))
server_socket.setblocking(False)  # Non-blocking for asyncio

print("Server is Up and Listening")

# --- Helper function to control LEDs ---
def set_led_color(color):
    if color == "yellow":
        greenLED.off()
        redLED.off()
        yellowLED.on()
    elif color == "red":
        greenLED.off()
        yellowLED.off()
        redLED.on()
    elif color == "green":
        redLED.off()
        yellowLED.off()
        greenLED.on()
    elif color == "off":
        redLED.off()
        yellowLED.off()
        greenLED.off()

# --- Asynchronous Server Task (Runs on Core 0) ---
async def run_server():
    print('Async Server (Core 0) task started.')
    while True:
        try:
            color_bytes, client_address = server_socket.recvfrom(1024)
            color = color_bytes.decode()
            print(f"[Core 0] Client Request: {color}")

            set_led_color(color)

            data = "LED " + color + " executed"
            server_socket.sendto(data.encode(), client_address)

            await asyncio.sleep(1) # Async sleep

        except OSError as e:
            if e.args[0] == 11:
                pass # No data, just yield
            else:
                print(f"Socket Error: {e}")
                raise

        await asyncio.sleep(0) # Yield control

# --- New Task for Core 1 ---
def core1_task():
    """This function will run on Core 1."""
    print("Blinker (Core 1) task started.")
    while True:
        # This task can use blocking time.sleep()
        # without affecting the async server!
        onboard_led.on()
        time.sleep(0.5)
        onboard_led.off()
        time.sleep(0.5)

# --- Start the Core 1 Thread ---
# This launches core1_task on the second core.
_thread.start_new_thread(core1_task, ())

# --- Main function to start the asyncio event loop (Core 0) ---
async def main():
    await run_server()  # Run the server task

# --- Run the main async function ---
try:
    asyncio.run(main())
except KeyboardInterrupt:
    print("Program stopped by user")
finally:
    server_socket.close()
    wlan.disconnect()
    wlan.active(False)
    print("Socket closed, Wi-Fi disconnected.")