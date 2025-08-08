from PyQt5 import uic
from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *
import sys

class WidgetSignUp_page_staff_page2(QWidget):
    def __init__(self):
        super().__init__()
        uic.loadUi("UI/SignUp_page_staff_page2.ui", self)
        self.setWindowTitle("Железные дороги")
        
        self.btn_signup = self.findChild(QPushButton, "btn_signup")
        self.label_for_error = self.findChild(QLabel, "label_2")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    game = WidgetSignUp_page_staff_page2()
    game.show()
    sys.exit(app.exec_())