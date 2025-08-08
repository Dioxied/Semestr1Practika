from PyQt5 import uic
from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *
import sys

class WidgetSignUp_page_user(QWidget):
    def __init__(self):
        super().__init__()
        uic.loadUi("UI/SignUp_page_user.ui", self)
        self.setWindowTitle("Железные дороги")
        
        self.lineEdit_login = self.findChild(QLineEdit, "lineEdit_login")
        self.lineEdit_password = self.findChild(QLineEdit, "lineEdit_password")
        self.lineEdit_password_check = self.findChild(QLineEdit, "lineEdit_password_check")
        self.lineEdit_firstname = self.findChild(QLineEdit, "lineEdit_firstname")
        self.lineEdit_lastname = self.findChild(QLineEdit, "lineEdit_lastname")
        self.lineEdit_number_phone = self.findChild(QLineEdit, "lineEdit_number_phone")
        self.label_for_error = self.findChild(QLabel, "label_for_error")

        self.btn_return = self.findChild(QPushButton, "btn_return")
        self.btn_signup = self.findChild(QPushButton, "btn_signup")
  

if __name__ == "__main__":
    app = QApplication(sys.argv)
    game = WidgetSignUp_page_user()
    game.show()
    sys.exit(app.exec_())