import sys
from PyQt5.QtCore import QSize, Qt
from PyQt5.QtWidgets import (QWidget,QApplication,QMainWindow,QPushButton,QHBoxLayout,QVBoxLayout,QRadioButton)

# Subclass QMainWindow to customize your application's main window

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        """ To Set The Window Title"""
        self.setWindowTitle("My App")
        """ To Set the Fixed Window Size"""
#         self.setFixedSize(QSize(400, 300))
        """ To set Minimum Window Size"""
        self.setMinimumSize(QSize(400, 300))
        """ To set Maximum Window Size"""
        self.setMaximumSize(QSize(800, 600))
        layout1 = QHBoxLayout()
        layout2 = QVBoxLayout()
        redButton=QRadioButton("Red")
        greenButton=QRadioButton("Green")
        blueButton=QRadioButton("Blue")
        
        redButton.toggled.connect(self.redButtonSelected)
        greenButton.toggled.connect(self.greenButtonSelected)
        blueButton.toggled.connect(self.blueButtonSelected)
        
        redButton1=QRadioButton("Red")
        greenButton1=QRadioButton("Green")
        blueButton1=QRadioButton("Blue")
        layout1.addWidget(redButton)
        layout1.addWidget(greenButton)
        layout1.addWidget(blueButton)
        layout2.addLayout(layout1)
        layout2.addWidget(redButton1)
        layout2.addWidget(greenButton1)
        layout2.addWidget(blueButton1)
        widget = QWidget()
        widget.setLayout(layout2)
#         self.setCentralWidget(widget)
       
# Set the central widget of the Window.
        self.setCentralWidget(widget)
    def redButtonSelected(self,selected):
        if selected:
            print("Red Button Selected")
            
    def greenButtonSelected(self,selected):
        if selected:
            print("Green Button Selected")
            
    def blueButtonSelected(self,selected):
        if selected:
            print("Blue Button Selected")

app = QApplication(sys.argv)
window = MainWindow()
window.show()
app.exec()

