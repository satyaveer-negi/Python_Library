import sys
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QComboBox, QMainWindow
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("My App")
        widget = QComboBox()
        widget.addItems(["One", "Two", "Three"])
        
        """can set the widget editable where we can insert new values"""
#         widget.setEditable(True)
        """can change policy how to insert new value"""
#         widget.setInsertPolicy(QComboBox.InsertPolicy.InsertAlphabetically)
        """Has Attributes Listed Below"""
        widget.setInsertPolicy(QComboBox.InsertPolicy.NoInsert)
#         QComboBox.InsertPolicy.InsertAtTop 
#         QComboBox.InsertPolicy.InsertAtCurrent        
#         QComboBox.InsertPolicy.InsertAtBottom 
#         QComboBox.InsertPolicy.InsertAfterCurrent        
#         QComboBox.InsertPolicy.InsertBeforeCurrent        
#         QComboBox.InsertPolicy.InsertAlphabetically

        widget.currentIndexChanged.connect(self.index_changed)
        widget.currentTextChanged.connect(self.text_changed)
        self.setCentralWidget(widget)
    def index_changed(self, i): # i is an int
        print(i)
    def text_changed(self, s): # s is a str
        print(s)
app = QApplication(sys.argv)
window = MainWindow()
window.show()
app.exec()