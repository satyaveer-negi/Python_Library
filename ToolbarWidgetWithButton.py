import sys
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (QAction,QStatusBar,QApplication,QToolBar,QLabel,QMainWindow,QPushButton,QTabWidget,QWidget,)
from colorWidget import Color

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("My App")
        label = QLabel("Hello!")
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.setCentralWidget(label)
        toolbar = QToolBar("My main toolbar")
        self.addToolBar(toolbar)
        button_action = QAction("Your button", self)
        button_action.setStatusTip("This is your button")
        
        """Set Button Checkable"""
        button_action.setCheckable(True)

        button_action.triggered.connect(self.onMyToolBarButtonClick)
        toolbar.addAction(button_action)
        
        """Adding a StatusBar"""
        self.setStatusBar(QStatusBar(self))
        
    def onMyToolBarButtonClick(self, s):
        print("click", s)
app = QApplication(sys.argv)
window = MainWindow()
window.show()
app.exec()


