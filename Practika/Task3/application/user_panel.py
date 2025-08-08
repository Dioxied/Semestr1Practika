from PyQt5 import uic
from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *
import sys

class Widget(QWidget):
    def __init__(self):
        super().__init__()
        uic.loadUi("UI/Ui_user/main_window.ui", self)
        self.setWindowTitle("Железные дороги")
        
        # Page 1
        self.page1_label_for_fio = self.findChild(QLabel, "page1_label_40")
        self.page1_btn_refresh = self.findChild(QPushButton, "page1_pushButton_6")
        self.page1_edit_fio_name = self.findChild(QLineEdit, "page1_lineEdit")
        self.page1_edit_fio_famalt = self.findChild(QLineEdit, "page1_lineEdit_2")
        self.page1_btn_edit_fio = self.findChild(QPushButton, "page1_pushButton")
        self.page1_edit_birthdate = self.findChild(QDateEdit, "page1_dateEdit")
        self.page1_btn_edit_birthdate = self.findChild(QPushButton, "page1_pushButton_2")
        self.page1_edit_number_phone = self.findChild(QLineEdit, "page1_lineEdit_3")
        self.page1_btn_edit_number_phone = self.findChild(QPushButton, "page1_pushButton_3")
        self.page1_edit_email = self.findChild(QLineEdit, "page1_lineEdit_4")
        self.page1_btn_edit_email = self.findChild(QPushButton, "page1_pushButton_4")
        self.page1_edit_type_document_select = self.findChild(QComboBox, "page1_comboBox")
        self.page1_edit_type_document_number = self.findChild(QLineEdit, "page1_lineEdit_5")
        self.page1_btn_edit_type_document = self.findChild(QPushButton, "page1_pushButton_5")

        # Page 2
        self.page2_table_routes = self.findChild(QTableWidget, "page2_tableWidget")
        self.page2_btn_refresh = self.findChild(QPushButton, "page2_pushButton")
        self.page2_select_sort_start = self.findChild(QComboBox, "page2_comboBox")
        self.page2_select_sort_end = self.findChild(QComboBox, "page2_comboBox_2")
        self.page2_select_sort_type_train = self.findChild(QComboBox, "page2_comboBox_3")

        # Page 3
        self.page3_select_route = self.findChild(QComboBox, "page3_comboBox")
        self.page3_label_station_start = self.findChild(QLabel, "page3_label_14")
        self.page3_label_station_end = self.findChild(QLabel, "page3_label_15")
        self.page3_label_train = self.findChild(QLabel, "page3_label_16")
        self.page3_select_place = self.findChild(QLineEdit, "page3_lineEdit")
        self.page3_label_wagon_and_place = self.findChild(QLabel, "page3_label_18")
        self.page3_label_price = self.findChild(QLabel, "page3_label_19")
        self.page3_btn_buy = self.findChild(QPushButton, "page3_pushButton")
        self.tab = self.findChild(QTabWidget, "tabWidget")

        # Page 4
        self.page3_btn_refresh = self.findChild(QPushButton, "page4_pushButton")
        self.page3_table_tickets = self.findChild(QTableWidget, "page4_tableWidget")
        


if __name__ == "__main__":
    app = QApplication(sys.argv)
    game = Widget()
    game.show()
    sys.exit(app.exec_())