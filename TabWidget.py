import sys
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (QApplication,QToolBar,QLabel,QMainWindow,QPushButton,QTabWidget,QWidget,)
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
    def onMyToolBarButtonClick(self, s):
        print("click", s)
app = QApplication(sys.argv)
window = MainWindow()
window.show()
app.exec()