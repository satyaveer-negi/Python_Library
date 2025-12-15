import sys
from PyQt5.QtWidgets import (QApplication, QWidget, QVBoxLayout, QHBoxLayout, 
                             QPushButton, QLabel, QSlider, QMainWindow)
from PyQt5.QtCore import Qt, QObject, QThread, pyqtSignal, pyqtSlot
import time
import socket

# --- Worker Class ---
# This class will live on a separate thread and handle all blocking network code.
class Worker(QObject):
    # Signals to send data back to the main GUI thread
    data_received = pyqtSignal(str)
    error = pyqtSignal(str)
    
    # Server address
    server_address = ('192.168.0.104', 12345)

    @pyqtSlot(str)  # This is the "slot" that receives the signal to do work
    def sendColor(self, color):
        """
        Sends a color command and waits for a reply on the worker thread.
        """
        try:
            # Sockets should be created and used within the thread
            client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            client_socket.settimeout(3.0)  # Set 3-second timeout

            myColor = color.lower()
            print(f"Worker Thread: Sending '{myColor}'")
            
            client_socket.sendto(myColor.encode(), self.server_address)
            
            # This is now a blocking call, but on the worker thread (which is OK!)
            data, address = client_socket.recvfrom(1024)
            
            # Send the result back to the GUI thread via a signal
            self.data_received.emit(data.decode())

        except socket.timeout:
            self.error.emit("Error: Server timed out.")
        except Exception as e:
            self.error.emit(f"Error: {str(e)}")
        finally:
            client_socket.close()  # Clean up the socket


# --- Main Application Window ---
class MainWindow(QMainWindow):  # <-- CHANGED from QWidget
    # A signal to tell the worker thread to start sending data
    trigger_send = pyqtSignal(str)

    def __init__(self):
        super().__init__()
        
        # --- Setup the Worker Thread ---
        self.thread = QThread()          # Create the thread
        self.worker = Worker()           # Create the worker object
        self.worker.moveToThread(self.thread)  # Move worker to the thread

        # Connect signals:
        self.trigger_send.connect(self.worker.sendColor)
        self.worker.data_received.connect(self.on_data_received)
        self.worker.error.connect(self.on_error)
        
        # Start the thread!
        self.thread.start()
        
        # --- Build the UI ---
        self.setWindowTitle("My Grand Widget")
        self.setGeometry(100, 100, 800, 600)

        # --- QMainWindow Change ---
        # QMainWindow needs a central widget to hold the layout
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Apply the layout to the central widget, not 'self'
        widgetBox = QVBoxLayout(central_widget)
        # --- End QMainWindow Change ---

        buttonBox = QHBoxLayout()

        greenButton = QPushButton("Green Button")
        greenButton.setStyleSheet("background-color:green;color: white;")
        greenButton.clicked.connect(self.greenButtonPressed)
        buttonBox.addWidget(greenButton)

        yellowButton = QPushButton("Yellow Button")
        yellowButton.setStyleSheet("background-color:yellow;color: white;")
        yellowButton.clicked.connect(self.yellowButtonPressed)
        buttonBox.addWidget(yellowButton)

        redButton = QPushButton("Red Button")
        redButton.setStyleSheet("background-color:red;color: white;")
        redButton.clicked.connect(self.redButtonPressed)
        buttonBox.addWidget(redButton)

        offButton = QPushButton("Off Button")
        offButton.setStyleSheet("background-color:black;color: white;")
        offButton.clicked.connect(self.offButtonPressed)
        buttonBox.addWidget(offButton)

        widgetBox.addLayout(buttonBox)

        # --- Slider ---
        self.sliderLabel = QLabel("Frequency : 1 Hz")
        self.sliderLabel.setAlignment(Qt.AlignCenter)
        self.sliderLabel.setStyleSheet("font-size: 24px;padding 2px;")
        widgetBox.addWidget(self.sliderLabel)

        slider = QSlider(Qt.Horizontal)
        slider.setMinimum(1)
        slider.setMaximum(40)
        slider.setValue(10)
        slider.setTickPosition(QSlider.TicksBelow)
        slider.setTickInterval(5)
        slider.valueChanged.connect(self.sliderValueChanged)
        widgetBox.addWidget(slider)

        # --- Status Label ---
        self.statusLabel = QLabel("Click a color button to send a command...")
        self.statusLabel.setAlignment(Qt.AlignCenter)
        widgetBox.addWidget(self.statusLabel)

        widgetBox.addStretch()
        # No self.setLayout() needed for QMainWindow


    # --- Button Click Methods ---
    def greenButtonPressed(self):
        print("GUI: green button clicked")
        self.statusLabel.setText("Sending GREEN...")
        self.trigger_send.emit("GREEN")

    def yellowButtonPressed(self):
        print("GUI: yellow button clicked")
        self.statusLabel.setText("Sending YELLOW...")
        self.trigger_send.emit("YELLOW")

    def redButtonPressed(self):
        print("GUI: red button clicked")
        self.statusLabel.setText("Sending RED...")
        self.trigger_send.emit("RED")

    def offButtonPressed(self):
        print("GUI: off button clicked")
        self.statusLabel.setText("Sending OFF...")
        self.trigger_send.emit("OFF")
    
    # --- Other UI Slots ---
    def sliderValueChanged(self, sliderValue):
        frequency = sliderValue / 10
        self.sliderLabel.setText(f"Frequency: {frequency} Hz")
        print(f"Frequency: {frequency}")

    # --- Worker Result Slots ---
    @pyqtSlot(str)
    def on_data_received(self, data):
        """Called by the worker thread when data is received."""
        print("GUI: Received Data:", data)
        self.statusLabel.setText(f"Server replied: '{data}'")

    @pyqtSlot(str)
    def on_error(self, error_message):
        """Called by the worker thread when an error occurs."""
        print("GUI: Error:", error_message)
        self.statusLabel.setText(error_message)

    # --- Cleanup ---
    def closeEvent(self, event):
        """Properly shut down the thread when the window closes."""
        print("Closing thread...")
        self.thread.quit()
        self.thread.wait() # Wait for thread to finish
        event.accept()


# --- Main execution ---
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())