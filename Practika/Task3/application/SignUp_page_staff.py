from PyQt5 import uic
from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *
import sys

class WidgetSignUp_page_staff(QWidget):
    def __init__(self):
        super().__init__()
        uic.loadUi("UI/SignUp_page_staff.ui", self)
        self.setWindowTitle("Железные дороги")
        
        self.lineEdit_login = self.findChild(QLineEdit, "lineEdit_login")
        self.lineEdit_password = self.findChild(QLineEdit, "lineEdit_password")
        self.lineEdit_password_check = self.findChild(QLineEdit, "lineEdit_password_check")
        self.lineEdit_firstname = self.findChild(QLineEdit, "lineEdit_firstname")
        self.lineEdit_lastname = self.findChild(QLineEdit, "lineEdit_lastname")
        self.lineEdit_number_phone = self.findChild(QLineEdit, "lineEdit_number_phone")
        self.comboBox_type_document = self.findChild(QComboBox, "comboBox_type_document")
        self.lineEdit_number_document = self.findChild(QLineEdit, "lineEdit_number_document")
        self.comboBox_staff_position = self.findChild(QComboBox, "comboBox_staff_position")
        self.btn_return = self.findChild(QPushButton, "btn_return")
        self.btn_signup = self.findChild(QPushButton, "btn_signup")
        self.label_for_error = self.findChild(QLabel, "label_for_error")
  

if __name__ == "__main__":
    app = QApplication(sys.argv)
    game = WidgetSignUp_page_staff()
    game.show()
    sys.exit(app.exec_())