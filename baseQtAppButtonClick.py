import sys
from PyQt5.QtCore import QSize, Qt
from PyQt5.QtWidgets import (QApplication,QMainWindow,QPushButton,)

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
        button = QPushButton("Press Me!")
        button.setCheckable(True)
        button.clicked.connect(self.buttonClick)
        button.clicked.connect(self.buttonChecked)
# Set the central widget of the Window.
        self.setCentralWidget(button)
    
    def buttonClick(self):
        print("button Clicked")
        
    def buttonChecked(self,checked):
        print("button Checked",checked)
app = QApplication(sys.argv)
window = MainWindow()
window.show()
app.exec()
