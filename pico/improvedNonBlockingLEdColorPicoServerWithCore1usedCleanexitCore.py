import network
import usocket as socket
import secrets
import time
import machine
import uasyncio as asyncio
import _thread

# --- 1. Create a lock and a shared "running" flag ---
# This lock protects the 'running' variable
running_lock = _thread.allocate_lock()
# This global flag will tell Core 1 when to stop
running = True

# --- Pin Setup ---
greenLED = machine.Pin(14, machine.Pin.OUT)
yellowLED = machine.Pin(15, machine.Pin.OUT)
redLED = machine.Pin(16, machine.Pin.OUT)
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
server_socket.setblocking(False)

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

            await asyncio.sleep(1)

        except OSError as e:
            if e.args[0] == 11:
                pass
            else:
                print(f"Socket Error: {e}")
                raise

        # --- 2. Check the global running flag ---
        # If Core 0 is stopping, this will also stop the asyncio loop.
        with running_lock:
            if not running:
                break
        
        await asyncio.sleep(0) # Yield control
    
    print("Async Server (Core 0) task stopping.")

# --- Task for Core 1 (Blinker) ---
def core1_task():
    """This function will run on Core 1."""
    print("Blinker (Core 1) task started.")
    
    while True:
        # --- 3. Check the "running" flag before doing work ---
        # We must use the lock to safely read the variable.
        with running_lock:
            if not running:
                onboard_led.off()
                break  # Exit the while loop
        
        # If we are running, do the work
        onboard_led.on()
        time.sleep(0.5)
        onboard_led.off()
        time.sleep(0.5)

    # --- Cleanup for Core 1 ---
    onboard_led.off() # Ensure LED is off
    print("Blinker (Core 1) task stopping.")

# --- Start the Core 1 Thread ---
_thread.start_new_thread(core1_task, ())

# --- Main function to start the asyncio event loop (Core 0) ---
async def main():
    await run_server()

# --- Run the main async function ---
try:
    asyncio.run(main())
except KeyboardInterrupt:
    print("Program stopped by user (Ctrl+C)")
finally:
    # --- 4. Signal Core 1 to stop and clean up ---
    print("Main (Core 0) stopping... Signaling Core 1.")
    
    # Use the lock to safely set the flag
    with running_lock:
        running = False
    
    # Give Core 1 a moment to see the flag and exit its loop
    time.sleep(1) 
    print("Core 1 should be stopped.")
    
    # Now clean up Core 0 resources
    server_socket.close()
    wlan.disconnect()
    wlan.active(False)
    print("Socket closed, Wi-Fi disconnected. Exiting.")