import sys
from PyQt5.QtWidgets import (QApplication, QWidget, QVBoxLayout, QHBoxLayout, 
                             QPushButton, QLabel, QSlider, QMainWindow)
from PyQt5.QtCore import Qt, QObject, QThread, pyqtSignal, pyqtSlot
import socket

# --- Worker Class (Handles all network operations on a separate thread) ---
# This class is unchanged. It correctly moves blocking code off the GUI thread.
class Worker(QObject):
    # Signals to send data back to the main GUI thread
    data_received = pyqtSignal(str)
    error = pyqtSignal(str)
    
    # Server address for your ESP32/Pico
    server_address = ('192.168.0.104', 12345)

    @pyqtSlot(str)
    def sendColor(self, color):
        """Sends a color command and waits for a reply on the worker thread."""
        try:
            # Sockets are created and used within the thread for safety
            client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            client_socket.settimeout(3.0)  # Don't wait forever, 3-second timeout

            myColor = color.lower()
            print(f"Worker Thread: Sending '{myColor}'")
            
            client_socket.sendto(myColor.encode(), self.server_address)
            
            # This is a blocking call, but it's okay because it's on the worker thread!
            data, address = client_socket.recvfrom(1024)
            
            # Send the result back to the GUI thread via a signal
            self.data_received.emit(data.decode())

        except socket.timeout:
            self.error.emit("Error: Server timed out.")
        except Exception as e:
            self.error.emit(f"Error: {str(e)}")
        finally:
            client_socket.close()


# --- Main Application Window (Now inheriting from QMainWindow) ---
class MainWindow(QMainWindow):
    # A signal to tell the worker thread to start sending a command
    trigger_send = pyqtSignal(str)

    def __init__(self):
        super().__init__()
        
        # --- 1. Setup the Worker Thread ---
        self.thread = QThread()
        self.worker = Worker()
        self.worker.moveToThread(self.thread)

        # Connect signals between the GUI and the worker
        self.trigger_send.connect(self.worker.sendColor)
        self.worker.data_received.connect(self.on_data_received)
        self.worker.error.connect(self.on_error)
        
        # Start the thread's event loop
        self.thread.start()
        
        # --- 2. Configure the Main Window ---
        self.setWindowTitle("LED Controller")
        self.setGeometry(100, 100, 800, 400) # Adjusted height slightly

        # --- 3. Create a Central Widget and Layout ---
        # QMainWindow requires a "central widget" that holds all other UI elements.
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # This is the main layout for the central widget
        widgetBox = QVBoxLayout(central_widget)

        # --- 4. Create the UI Elements ---
        buttonBox = QHBoxLayout()

        greenButton = QPushButton("Green")
        greenButton.setStyleSheet("background-color: #2ECC71; color: white; font-size: 16px; padding: 10px;")
        greenButton.clicked.connect(self.greenButtonPressed)
        buttonBox.addWidget(greenButton)

        yellowButton = QPushButton("Yellow")
        yellowButton.setStyleSheet("background-color: #F1C40F; color: white; font-size: 16px; padding: 10px;")
        yellowButton.clicked.connect(self.yellowButtonPressed)
        buttonBox.addWidget(yellowButton)

        redButton = QPushButton("Red")
        redButton.setStyleSheet("background-color: #E74C3C; color: white; font-size: 16px; padding: 10px;")
        redButton.clicked.connect(self.redButtonPressed)
        buttonBox.addWidget(redButton)

        offButton = QPushButton("Off")
        offButton.setStyleSheet("background-color: #34495E; color: white; font-size: 16px; padding: 10px;")
        offButton.clicked.connect(self.offButtonPressed)
        buttonBox.addWidget(offButton)
        
        # Add the button layout to the main vertical layout
        widgetBox.addLayout(buttonBox)

        # Slider Label
        self.sliderLabel = QLabel("Frequency : 1 Hz")
        self.sliderLabel.setAlignment(Qt.AlignCenter)
        self.sliderLabel.setStyleSheet("font-size: 24px; padding: 15px;")
        widgetBox.addWidget(self.sliderLabel)

        # Slider
        slider = QSlider(Qt.Horizontal)
        slider.setMinimum(1)
        slider.setMaximum(40)
        slider.setValue(10)
        slider.setTickPosition(QSlider.TicksBelow)
        slider.setTickInterval(5)
        slider.valueChanged.connect(self.sliderValueChanged)
        widgetBox.addWidget(slider)

        # Status Label to show server replies
        self.statusLabel = QLabel("Click a color button to send a command.")
        self.statusLabel.setAlignment(Qt.AlignCenter)
        self.statusLabel.setStyleSheet("color: grey; font-size: 14px; padding-top: 10px;")
        widgetBox.addWidget(self.statusLabel)

        widgetBox.addStretch()

    # --- UI Event Handlers (Slots) ---
    def greenButtonPressed(self):
        print("GUI: green button clicked")
        self.statusLabel.setText("Sending 'green'...")
        self.trigger_send.emit("GREEN")

    def yellowButtonPressed(self):
        print("GUI: yellow button clicked")
        self.statusLabel.setText("Sending 'yellow'...")
        self.trigger_send.emit("YELLOW")

    def redButtonPressed(self):
        print("GUI: red button clicked")
        self.statusLabel.setText("Sending 'red'...")
        self.trigger_send.emit("RED")

    def offButtonPressed(self):
        print("GUI: off button clicked")
        self.statusLabel.setText("Sending 'off'...")
        self.trigger_send.emit("OFF")
    
    def sliderValueChanged(self, sliderValue):
        frequency = sliderValue / 10
        self.sliderLabel.setText(f"Frequency: {frequency} Hz")
        print(f"Frequency set to: {frequency}")
        
    # --- Worker Result Handlers (Slots) ---
    @pyqtSlot(str)
    def on_data_received(self, data):
        """This function is called safely from the worker thread."""
        print("GUI: Received Data:", data)
        self.statusLabel.setText(f"✅ Server replied: '{data}'")

    @pyqtSlot(str)
    def on_error(self, error_message):
        """This function is called safely from the worker thread on an error."""
        print("GUI: Error:", error_message)
        self.statusLabel.setText(f"❌ {error_message}")

    # --- Cleanup ---
    def closeEvent(self, event):
        """Properly shut down the thread when the window closes."""
        print("Closing thread...")
        self.thread.quit()
        self.thread.wait() # Wait for the thread to finish cleanly
        event.accept()


# --- Main execution block ---
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())