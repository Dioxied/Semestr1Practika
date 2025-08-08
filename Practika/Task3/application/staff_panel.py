from PyQt5 import uic
from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *
import sys

class Widget(QWidget):
    def __init__(self):
        super().__init__()
        uic.loadUi("UI/Ui_staff/main_window.ui", self)
        self.setWindowTitle("Железные дороги")
        
        self.page1_label_for_info = self.findChild(QLabel, "page1_label_2")
        self.page1_edit_fio_name = self.findChild(QLineEdit, "page1_lineEdit")
        self.page1_edit_fio_famaly = self.findChild(QLineEdit, "page1_lineEdit_2")
        self.page1_btn_edit_fio = self.findChild(QPushButton, "page1_pushButton")
        self.page1_edit_birthdate = self.findChild(QDateEdit, "page1_dateEdit")
        self.page1_btn_edit_birthdate = self.findChild(QPushButton, "page1_pushButton_2")
        self.page1_edit_number_phone = self.findChild(QLineEdit, "page1_lineEdit_3")
        self.page1_btn_edit_number_phone = self.findChild(QPushButton, "page1_pushButton_3")
        self.page1_edit_email = self.findChild(QLineEdit, "page1_lineEdit_4")
        self.page1_btn_edit_email = self.findChild(QPushButton, "page1_pushButton_4")

        self.page2_table_trains = self.findChild(QTableWidget, "page2_tableWidget")
        self.page2_btn_refresh = self.findChild(QPushButton, "page2_pushButton")

        self.page2_select_number_train = self.findChild(QCheckBox, "page2_checkBox")
        self.page2_select_name_train = self.findChild(QCheckBox, "page2_checkBox_2")
        self.page2_select_type_train = self.findChild(QCheckBox, "page2_checkBox_3")
        self.page2_select_count_wagons_train = self.findChild(QCheckBox, "page2_checkBox_4")
        self.page2_select_route_train = self.findChild(QCheckBox, "page2_checkBox_5")
        self.page2_select_status_train = self.findChild(QCheckBox, "page2_checkBox_6")

        self.page3_table_trains = self.findChild(QTableWidget, "page3_tableWidget_2")
        self.page3_btn_refresh = self.findChild(QPushButton, "page3_pushButton_2")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    game = Widget()
    game.show()
    sys.exit(app.exec_())