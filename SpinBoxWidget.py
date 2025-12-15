import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QSpinBox,QDoubleSpinBox
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("My App")
#         widget = QSpinBox()
        """ SpinBox for Integer and DoubleSpinBox for float Value """
        widget = QDoubleSpinBox()
        
        """Set Minimum and Maximum Value"""
        widget.setMinimum(-10)
        widget.setMaximum(3)
        # Or: widget.setRange(-10,3)
        
        """Set Suffix and Prefix for Value"""
        widget.setPrefix("$")
        widget.setSuffix("c")
        
        """ Integer for spinBox while DoubleSpinBox can have decimal value"""
#         widget.setSingleStep(2) 
        widget.setSingleStep(0.1) 
        widget.valueChanged.connect(self.value_changed)
        widget.textChanged.connect(self.value_changed_str)
        self.setCentralWidget(widget)
    def value_changed(self, i):
        print("i",i)
    def value_changed_str(self, s):
        print(s)
app = QApplication(sys.argv)
window = MainWindow()
window.show()
app.exec()