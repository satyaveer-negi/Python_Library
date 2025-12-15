import sys
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (QApplication,QGridLayout,QRadioButton,QLabel,QMainWindow,QWidget,)
from colorWidget import Color
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()  
        """ To Set The Window Title"""
        self.setWindowTitle("My App")
        """ To Set the Fixed Window Size"""
#         self.setFixedSize(QSize(400, 300))
        """ To set Minimum Window Size"""
#         self.setMinimumSize(QSize(400, 300))
        """ To set Maximum Window Size"""
#         self.setMaximumSize(QSize(800, 600))
        layout = QGridLayout()
        
        redButton=QRadioButton("Red")
        greenButton=QRadioButton("Green")
        blueButton=QRadioButton("Blue")
        
        redButton.toggled.connect(self.redButtonSelected)
        greenButton.toggled.connect(self.greenButtonSelected)
        blueButton.toggled.connect(self.blueButtonSelected)
        
        redButton1=QRadioButton("Red")
        greenButton1=QRadioButton("Green")
        blueButton1=QRadioButton("Blue")
        
        layout.addWidget(redButton, 0, 0)
        layout.addWidget(greenButton, 0, 1)
        layout.addWidget(blueButton, 0,2)
        
        layout.addWidget(redButton1, 1, 0)
        layout.addWidget(greenButton1, 1, 1)
        layout.addWidget(blueButton1, 1,2)
#         layout.addWidget(Color("purple"), 2, 1)
        widget = QWidget()
        widget.setLayout(layout)   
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