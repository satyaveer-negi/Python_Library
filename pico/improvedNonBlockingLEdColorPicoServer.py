import network
import usocket as socket
import secrets
import time
import machine
import uasyncio as asyncio  # Import the asyncio library

# --- Pin Setup ---
greenLED = machine.Pin(14, machine.Pin.OUT)
yellowLED = machine.Pin(15, machine.Pin.OUT)
redLED = machine.Pin(16, machine.Pin.OUT)

# --- Wi-Fi Connection (This part can remain blocking) ---
wlan = network.WLAN(network.STA_IF)
wlan.active(True)
wlan.connect(secrets.SSID, secrets.PASSWORD)

print("Connecting to Wi-Fi...")
while not wlan.isconnected():
    pass  # Wait for connection

print("Connection Successful")
print('Wifi Connected')
print(wlan.ifconfig()[0])

# --- Setup UDP Server Socket ---
server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_socket.bind((wlan.ifconfig()[0], 12345))
server_socket.setblocking(False)  # <-- Set the socket to non-blocking

print("Server is Up and Listening")

# --- Helper function to control LEDs ---
# (Cleaner than multiple if-statements)
def set_led_color(color):
    """Turns on the specified LED and turns off the others."""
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
    else:
        print(f"Unknown color request: {color}")

# --- Asynchronous Server Task ---
async def run_server():
    """
    Asynchronously waits for and processes UDP packets.
    """
    print('Server task started. Waiting for requests...')
    while True:
        try:
            # Try to receive data (non-blocking)
            color_bytes, client_address = server_socket.recvfrom(1024)

            # --- Data Received ---
            color = color_bytes.decode()
            print("Client Request:", color)
            print("From Client", client_address)

            # Set LED color
            set_led_color(color)

            # Send reply
            data = "LED " + color + " executed"
            server_socket.sendto(data.encode(), client_address)
            print(f'Sent data to {client_address}')

            # Replicate original 1-second delay, but asynchronously
            await asyncio.sleep(1)

        except OSError as e:
            if e.args[0] == 11:  # errno 11 = EAGAIN / EWOULDBLOCK
                # No data available, which is normal for non-blocking.
                # We don't need to do anything, just let the loop continue.
                pass
            else:
                # A different, real error occurred
                print(f"Socket Error: {e}")
                raise  # Re-raise the error to stop the program

        # --- IMPORTANT ---
        # Yield control to the asyncio scheduler.
        # This allows other async tasks to run.
        await asyncio.sleep(0)

# --- Main function to start the event loop ---
async def main():
    # You could add other tasks here to run concurrently
    # Example: asyncio.create_task(blink_onboard_led())
    await run_server()  # Run the server task forever

# --- Run the main async function ---
try:
    asyncio.run(main())
except KeyboardInterrupt:
    print("Program stopped by user")
finally:
    # Clean up resources
    server_socket.close()
    wlan.disconnect()
    wlan.active(False)
    print("Socket closed, Wi-Fi disconnected.")