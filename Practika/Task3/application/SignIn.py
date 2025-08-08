from PyQt5 import uic
from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *
import sys

class WidgetSignIn(QWidget):
    def __init__(self):
        super().__init__()
        uic.loadUi("UI/SignIn.ui", self)
        self.setWindowTitle("Железные дороги")
        
        self.lineEdit_login = self.findChild(QLineEdit, "lineEdit_login")
        self.lineEdit_password = self.findChild(QLineEdit, "lineEdit_password")
        self.btn_signin = self.findChild(QPushButton, "btn_signin")
        self.btn_signup = self.findChild(QPushButton, "btn_signup")
        self.label_for_error = self.findChild(QLabel, "label_for_error")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    game = WidgetSignIn()
    game.show()
    sys.exit(app.exec_())