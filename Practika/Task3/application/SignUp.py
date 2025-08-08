from PyQt5 import uic
from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *
import sys

class WidgetSignUp(QWidget):
    def __init__(self):
        super().__init__()
        uic.loadUi("UI/SignUp.ui", self)
        self.setWindowTitle("Железные дороги")
        
        self.btn_user = self.findChild(QPushButton, "btn_user")
        self.btn_staff = self.findChild(QPushButton, "btn_staff")
        self.btn_return = self.findChild(QPushButton, "btn_return")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    game = WidgetSignUp()
    game.show()
    sys.exit(app.exec_())