from PyQt5.QtWidgets import QApplication, QMainWindow, QStackedWidget, QVBoxLayout, QWidget
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from PyQt5.QtWidgets import *
import SignIn, SignUp, SignUp_page_staff, SignUp_page_staff_page2, SignUp_page_user, SignUp_page_user_page2, captcha, admin_panel, staff_panel, user_panel
import db
import random
import datetime
import shutil
import logging

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("ЖД")
        self.setWindowIcon(QIcon("data/UI/icon.ico"))
        self.setGeometry(510, 200, 900, 650)
        self.setFixedSize(900, 650)
        self.setWindowFlags(self.windowFlags() & ~Qt.WindowMaximizeButtonHint)
        logging.basicConfig(filename='test_results.log', level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
        
        logging.info("Настройка окна завершена")
        self.stacked_widget = QStackedWidget()
        self.username = ""
        self.type_user = ""

        self.page1 = SignIn.WidgetSignIn()
        self.page2 = SignUp.WidgetSignUp()
        self.page3 = SignUp_page_staff.WidgetSignUp_page_staff()
        self.page4 = SignUp_page_staff_page2.WidgetSignUp_page_staff_page2()
        self.page5 = SignUp_page_user.WidgetSignUp_page_user()
        self.page6 = SignUp_page_user_page2.WidgetSignUp_page_user_page2()
        self.page7 = admin_panel.WidgetAdmin_panel()
        self.page8 = staff_panel.Widget()
        self.page9 = user_panel.Widget()

        self.stacked_widget.addWidget(self.page1)
        self.stacked_widget.addWidget(self.page2)
        self.stacked_widget.addWidget(self.page3)
        self.stacked_widget.addWidget(self.page4)
        self.stacked_widget.addWidget(self.page5)
        self.stacked_widget.addWidget(self.page6)
        self.stacked_widget.addWidget(self.page7)
        self.stacked_widget.addWidget(self.page8)
        self.stacked_widget.addWidget(self.page9)
        
        # Page 1
        self.page1_lineEdit_login = self.page1.lineEdit_login
        self.page1_lineEdit_password = self.page1.lineEdit_password
        self.page1_btn_signin = self.page1.btn_signin
        self.page1_btn_signup = self.page1.btn_signup
        self.page1_label_for_error = self.page1.label_for_error

        self.page1_btn_signin.clicked.connect(self.func_page1_btn_signin)
        self.page1_btn_signup.clicked.connect(self.func_page1_btn_signup)

        # Page 2
        self.page2_btn_user = self.page2.btn_user
        self.page2_btn_staff = self.page2.btn_staff
        self.page2_btn_return = self.page2.btn_return

        self.page2_btn_user.clicked.connect(self.func_page2_btn_user)
        self.page2_btn_staff.clicked.connect(self.func_page2_btn_staff)
        self.page2_btn_return.clicked.connect(self.func_page2_btn_return)

        # Page 3
        self.page3_lineEdit_login = self.page3.lineEdit_login
        self.page3_lineEdit_password = self.page3.lineEdit_password
        self.page3_lineEdit_password_check = self.page3.lineEdit_password_check
        self.page3_lineEdit_firstname = self.page3.lineEdit_firstname
        self.page3_lineEdit_lastname = self.page3.lineEdit_lastname
        self.page3_lineEdit_number_phone = self.page3.lineEdit_number_phone
        self.page3_comboBox_type_document = self.page3.comboBox_type_document
        self.page3_lineEdit_number_document = self.page3.lineEdit_number_document
        self.page3_comboBox_staff_position = self.page3.comboBox_staff_position
        self.page3_btn_return = self.page3.btn_return
        self.page3_btn_signup = self.page3.btn_signup
        self.page3_label_for_error = self.page3.label_for_error

        self.page3_btn_return.clicked.connect(self.func_page3_btn_return)
        self.page3_btn_signup.clicked.connect(self.func_page3_btn_signup)

        # Page 4
        self.page4_btn_signup = self.page4.btn_signup
        self.page4_btn_signup.clicked.connect(self.func_page4_btn_signup)
        self.page4_label_for_error = self.page4.label_for_error

        # Page 5
        self.page5_lineEdit_login = self.page5.lineEdit_login
        self.page5_lineEdit_password = self.page5.lineEdit_password
        self.page5_lineEdit_password_check = self.page5.lineEdit_password_check
        self.page5_lineEdit_firstname = self.page5.lineEdit_firstname
        self.page5_lineEdit_lastname = self.page5.lineEdit_lastname
        self.page5_lineEdit_number_phone = self.page5.lineEdit_number_phone
        self.page5_btn_return = self.page5.btn_return
        self.page5_btn_signup = self.page5.btn_signup
        self.page5_label_for_error = self.page5.label_for_error

        self.page5_btn_return.clicked.connect(self.func_page5_btn_return)
        self.page5_btn_signup.clicked.connect(self.func_page5_btn_signup)

        # Page 6
        self.page6_btn_signup = self.page6.btn_signup
        self.page6_label_for_error = self.page6.label_for_error
        
        self.page6_btn_signup.clicked.connect(self.func_page6_btn_signup)

        # Page 7
        # Tab 1
        self.page7_stations_table = self.page7.page1_stations_table
        self.page7_btn_refresh = self.page7.page1_btn_refresh
        self.page7_lineedit_station_city = self.page7.page1_lineedit_station_city
        self.page7_lineedit_station_region = self.page7.page1_lineedit_station_region
        self.page7_lineedit_station_country = self.page7.page1_lineedit_station_country
        self.page7_lineedit_station_name = self.page7.page1_lineedit_station_name
        self.page7_btn_station_add = self.page7.page1_btn_station_add
        self.page7_station_label_for_error = self.page7.page1_station_label_for_error
        self.page7_combobox_station_delete = self.page7.page1_combobox_station_delete
        self.page7_btn_station_delete = self.page7.page1_btn_station_delete
        self.page7_combobox_station_platform = self.page7.page1_combobox_station_platform
        self.page7_combobox_select_type_platform = self.page7.page1_combobox_select_type_platform
        self.page7_lineedit_number_platform = self.page7.page1_lineedit_number_platform
        self.page7_lineedit_len_platform  = self.page7.page1_lineedit_len_platform 
        self.page7_lineedit_name_new_type_platform = self.page7.page1_lineedit_name_new_type_platform
        self.page7_btn_create_type_platform = self.page7.page1_btn_create_type_platform
        self.page7_btn_create_new_platform = self.page7.page1_btn_create_new_platform
        self.page7_platform_label_for_error = self.page7.page1_platform_label_for_error

        self.page7_btn_refresh.clicked.connect(self.func_page7_btn_refresh)
        self.page7_btn_create_new_platform.clicked.connect(self.func_page7_btn_add_platform_station)
        self.page7_btn_create_type_platform.clicked.connect(self.func_page7_btn_create_type_platform)
        self.page7_btn_station_add.clicked.connect(self.func_page7_btn_create_station)
        self.page7_btn_station_delete.clicked.connect(self.func_page7_btn_delete_station)

        self.page7_btn_edit_table = self.page7.page1_btn_edit_table
        self.page7_btn_edit_table_ready = self.page7.page1_btn_edit_table_ready
        self.page7_label_for_error = self.page7.page1_label_for_error
        self.page7_stacked_widget = self.page7.page1_stacked_widget

        self.page7_btn_edit_table.clicked.connect(self.func_page7_btn_edit_table)
        self.page7_btn_edit_table_ready.clicked.connect(self.func_page7_btn_edit_table_ready)

        # Tab 2
        self.page7_tab2_table_routes = self.page7.page2_table_routes
        self.page7_tab2_table_stops_routes = self.page7.page2_table_stops_routes
        self.page7_tab2_route_add_name = self.page7.page2_route_add_name
        self.page7_tab2_route_add_start_station = self.page7.page2_route_add_start_station
        self.page7_tab2_route_add_end_station = self.page7.page2_route_add_end_station
        self.page7_tab2_route_add_distance = self.page7.page2_route_add_distance
        self.page7_tab2_btn_add_route = self.page7.page2_btn_add_route
        self.page7_tab2_route_edit_name = self.page7.page2_route_edit_name
        self.page7_tab2_route_edit_select = self.page7.page2_route_edit_select
        self.page7_tab2_btn_edit_name_route = self.page7.page2_btn_edit_name_route
        self.page7_tab2_route_delete = self.page7.page2_route_delete
        self.page7_tab2_btn_delete_route = self.page7.page2_btn_delete_route
        self.page7_tab2_add_stop_route_route = self.page7.page2_add_stop_route_route
        self.page7_tab2_add_stop_route_station = self.page7.page2_add_stop_route_station
        self.page7_tab2_add_stop_route_time_first = self.page7.page2_add_stop_route_time_first
        self.page7_tab2_add_stop_route_time_second = self.page7.page2_add_stop_route_time_second
        self.page7_tab2_delete_stop_route_route = self.page7.page2_delete_stop_route_route
        self.page7_tab2_delete_stop_route_stopRoute = self.page7.page2_delete_stop_route_stopRoute
        self.page7_tab2_btn_refresh = self.page7.page2_btn_refresh
        self.page7_tab2_btn_add_stop_route = self.page7.page2_btn_add_stop_route
        self.page7_tab2_btn_delete_stop_route = self.page7.page2_btn_delete_stop_route

        self.page7_tab2_btn_refresh.clicked.connect(self.func_page7_tab2_btn_refresh)
        self.page7_tab2_table_routes.clicked.connect(self.func_page7_tab2_select_route_in_table)
        self.page7_tab2_btn_add_route.clicked.connect(self.func_page7_tab2_add_new_route)
        self.page7_tab2_btn_add_stop_route.clicked.connect(self.func_page7_tab2_add_stop_route)
        self.page7_tab2_delete_stop_route_route.currentTextChanged.connect(self.func_page7_tab2_select_route_for_defele_stop)
        self.page7_tab2_btn_delete_stop_route.clicked.connect(self.func_page7_tab2_delete_stop_route)
        self.page7_tab2_btn_delete_route.clicked.connect(self.func_page7_tab2_delete_route)
        self.page7_tab2_btn_edit_name_route.clicked.connect(self.func_page7_tab2_edit_name_route)

        self.page7_tab2_stacked_widget = self.page7.page2_stacked_widget
        self.page7_tab2_btn_edit_tables = self.page7.page2_btn_edit_tables
        self.page7_tab2_btn_edit_tables_ready = self.page7.page2_btn_edit_tables_ready
        self.page7_tab2_label_for_error = self.page7.page2_label_for_error

        self.page7_tab2_btn_edit_tables.clicked.connect(self.func_page7_tab2_btn_edit_tables)
        self.page7_tab2_btn_edit_tables_ready.clicked.connect(self.func_page7_tab2_btn_edit_tables_ready)

        # Tab 3
        self.page7_tab3_table_trains = self.page7.page3_table_trains
        self.page7_tab3_btn_refresh = self.page7.page3_btn_refresh
        self.page7_tab3_select_sort = self.page7.page3_select_sort
        self.page7_tab3_edit_name_train_select_train = self.page7.page3_edit_name_train_select_train
        self.page7_tab3_edit_name_train_new_name = self.page7.page3_edit_name_train_new_name
        self.page7_tab3_btn_edit_name = self.page7.page3_btn_edit_name
        self.page7_tab3_edit_train_route_select_train = self.page7.page3_edit_train_route_select_train
        self.page7_tab3_edit_train_route_select_route = self.page7.page3_edit_train_route_select_route
        self.page7_tab3_btn_edit_train_route = self.page7.page3_btn_edit_train_route
        self.page7_tab3_edit_train_status_select_train = self.page7.page3_edit_train_status_select_train
        self.page7_tab3_edit_train_status_select_status = self.page7.page3_edit_train_status_select_status
        self.page7_tab3_btn_edit_train_status = self.page7.page3_btn_edit_train_status
        self.page7_tab3_edit_train_count_wagons_select_train = self.page7.page3_edit_train_count_wagons_select_train
        self.page7_tab3_edit_train_count_wagons_new_count = self.page7.page3_edit_train_count_wagons_new_count
        self.page7_tab3_btn_edit_train_count_wagons = self.page7.page3_btn_edit_train_count_wagons
        self.page7_tab3_delete_train_select_train = self.page7.page3_delete_train_select_train
        self.page7_tab3_btn_delete_train = self.page7.page3_btn_delete_train
        self.page7_tab3_add_type_train_type = self.page7.page3_add_type_train_type
        self.page7_tab3_add_btn_type_train = self.page7.page3_add_btn_type_train
        self.page7_tab3_add_new_train_number = self.page7.page3_add_new_train_number
        self.page7_tab3_add_new_train_name = self.page7.page3_add_new_train_name
        self.page7_tab3_add_new_train_type = self.page7.page3_add_new_train_type
        self.page7_tab3_add_new_train_number_wagons = self.page7.page3_add_new_train_number_wagons
        self.page7_tab3_add_new_train_select_route = self.page7.page3_add_new_train_select_route
        self.page7_tab3_btn_add_new_train = self.page7.page3_btn_add_new_train
        self.page7_tab3_btn_select_img = self.page7.page3_btn_select_img
        self.page7_tab3_label_img = self.page7.page3_label_img

        self.page7_tab3_btn_refresh.clicked.connect(self.func_page7_tab3_btn_refresh)
        self.page7_tab3_btn_add_new_train.clicked.connect(self.func_page7_tab3_add_new_train)
        self.page7_tab3_add_btn_type_train.clicked.connect(self.func_page7_tab3_add_new_type)
        self.page7_tab3_btn_delete_train.clicked.connect(self.func_page7_tab3_delete_train)
        self.page7_tab3_btn_edit_name.clicked.connect(self.func_page7_tab3_edit_name_train)
        self.page7_tab3_btn_edit_train_count_wagons.clicked.connect(self.func_page7_tab3_edit_number_wagons_train)
        self.page7_tab3_btn_edit_train_route.clicked.connect(self.func_page7_tab3_edit_train_route)
        self.page7_tab3_btn_edit_train_status.clicked.connect(self.func_page7_tab3_edit_status_train)
        self.page7_tab3_select_sort.currentTextChanged.connect(self.func_page7_tab3_btn_refresh)

        self.page7_tab3_stacked_widget = self.page7.page3_stacked_widget
        self.page7_tab3_btn_edit_tables = self.page7.page3_btn_edit_tables
        self.page7_tab3_btn_edit_tables_ready = self.page7.page3_btn_edit_tables_ready
        self.page7_tab3_label_for_error = self.page7.page3_label_for_error

        self.page7_tab3_btn_edit_tables.clicked.connect(self.func_page7_tab3_btn_edit_tables)
        self.page7_tab3_btn_edit_tables_ready.clicked.connect(self.func_page7_tab3_btn_edit_tables_ready)

        self.page7_tab3_btn_select_img.clicked.connect(self.func_page7_tab3_upload_img)


        # Tab 4
        self.page7_tab4_table_tickets = self.page7.page4_table_tickets
        self.page7_tab4_btn_refresh = self.page7.page4_btn_refresh
        self.page7_tab4_label_for_fio = self.page7.page4_label_for_fio
        self.page7_tab4_btn_delete_ticket = self.page7.page4_btn_delete_ticket
        self.page7_tab4_edit_status_ticket = self.page7.page4_edit_status_ticket
        self.page7_tab4_btn_edit_status_ticket = self.page7.page4_btn_edit_status_ticket
        self.page7_tab4_label_for_sum_price_tickets = self.page7.page4_label_for_sum_price_tickets

        self.page7_tab4_btn_delete_ticket.clicked.connect(self.func_page7_tab4_delete_ticket)
        self.page7_tab4_btn_edit_status_ticket.clicked.connect(self.func_page7_tab4_edit_status_ticket)
        self.page7_tab4_btn_refresh.clicked.connect(self.func_page7_tab4_btn_refresh)
        self.page7_tab4_table_tickets.clicked.connect(self.func_page7_tab4_select_ticket)

        # Tab 5
        self.page7_tab5_table_staffs = self.page7.page5_table_staffs
        self.page7_tab5_sort_select = self.page7.page5_sort_select
        self.page7_tab5_label_for_info = self.page7.page5_label_for_info
        self.page7_tab5_label_verification = self.page7.page5_label_verification
        self.page7_tab5_btn_verification = self.page7.page5_btn_verification
        self.page7_tab5_edit_staff_station = self.page7.page5_edit_staff_station
        self.page7_tab5_btn_edit_staff_station = self.page7.page5_btn_edit_staff_station
        self.page7_tab5_edit_staff_position = self.page7.page5_edit_staff_position
        self.page7_tab5_btn_edit_staff_position = self.page7.page5_btn_edit_staff_position
        self.page7_tab5_btn_refresh = self.page7.page5_btn_refresh
        self.page7_tab5_add_type_document = self.page7.page5_add_type_document
        self.page7_tab5_btn_add_type_document = self.page7.page5_btn_add_type_document
        self.page7_tab5_add_staff_position = self.page7.page5_add_staff_position
        self.page7_tab5_btn_add_staff_position = self.page7.page5_btn_add_staff_position

        self.page7_tab5_table_staffs.clicked.connect(self.func_page7_tab5_select_staff)
        self.page7_tab5_sort_select.currentTextChanged.connect(self.func_page7_tab5_select_sort)
        self.page7_tab5_btn_refresh.clicked.connect(self.func_page7_tab5_btn_refresh)
        self.page7_tab5_btn_edit_staff_position.clicked.connect(self.func_page7_tab5_edit_position)
        self.page7_tab5_btn_edit_staff_station.clicked.connect(self.func_page7_tab5_edit_station)
        self.page7_tab5_btn_verification.clicked.connect(self.func_page7_tab5_ver_staff)
        self.page7_tab5_btn_add_type_document.clicked.connect(self.func_page7_tab5_add_type_document)
        self.page7_tab5_btn_add_staff_position.clicked.connect(self.func_page7_tab5_add_staff_position)

        # Tab 6
        self.page7_tab6_table_users = self.page7.page6_table_users
        self.page7_tab6_label_for_info = self.page7.page6_label_for_info
        self.page7_tab6_btn_delete_user = self.page7.page6_btn_delete_user
        self.page7_tab6_btn_refresh = self.page7.page6_btn_refresh

        self.page7_tab6_btn_refresh.clicked.connect(self.func_page7_tab6_bnt_refresh)
        self.page7_tab6_table_users.clicked.connect(self.func_page7_tab6_select_user)
        self.page7_tab6_btn_delete_user.clicked.connect(self.func_page7_tab6_delete_user)

        # Page 8
        # Tab 1
        self.page8_tab1_label_for_info = self.page8.page1_label_for_info
        self.page8_tab1_edit_fio_name = self.page8.page1_edit_fio_name
        self.page8_tab1_edit_fio_famaly = self.page8.page1_edit_fio_famaly
        self.page8_tab1_btn_edit_fio = self.page8.page1_btn_edit_fio
        self.page8_tab1_edit_birthdate = self.page8.page1_edit_birthdate
        self.page8_tab1_btn_edit_birthdate = self.page8.page1_btn_edit_birthdate
        self.page8_tab1_edit_number_phone = self.page8.page1_edit_number_phone
        self.page8_tab1_btn_edit_number_phone = self.page8.page1_btn_edit_number_phone
        self.page8_tab1_edit_email = self.page8.page1_edit_email
        self.page8_tab1_btn_edit_email = self.page8.page1_btn_edit_email

        self.page8_tab1_btn_edit_birthdate.clicked.connect(self.func_page8_tab1_edit_birthdate)
        self.page8_tab1_btn_edit_email.clicked.connect(self.func_page8_tab1_edit_email)
        self.page8_tab1_btn_edit_fio.clicked.connect(self.func_page8_tab1_edit_fio)
        self.page8_tab1_btn_edit_number_phone.clicked.connect(self.func_page8_tab1_edit_number_phone)


        # Tab 2
        self.page8_tab2_table_trains = self.page8.page2_table_trains
        self.page8_tab2_btn_refresh = self.page8.page2_btn_refresh

        self.page8_tab2_btn_refresh.clicked.connect(self.func_page8_tab2_btn_refresh)

        self.page8_tab2_select_number_train = self.page8.page2_select_number_train
        self.page8_tab2_select_name_train = self.page8.page2_select_name_train
        self.page8_tab2_select_type_train = self.page8.page2_select_type_train
        self.page8_tab2_select_count_wagons_train = self.page8.page2_select_count_wagons_train
        self.page8_tab2_select_route_train = self.page8.page2_select_route_train
        self.page8_tab2_select_status_train = self.page8.page2_select_status_train

        self.page8_tab2_select_number_train.clicked.connect(self.func_page8_tab2_btn_refresh)
        self.page8_tab2_select_name_train.clicked.connect(self.func_page8_tab2_btn_refresh)
        self.page8_tab2_select_type_train.clicked.connect(self.func_page8_tab2_btn_refresh)
        self.page8_tab2_select_count_wagons_train.clicked.connect(self.func_page8_tab2_btn_refresh)
        self.page8_tab2_select_route_train.clicked.connect(self.func_page8_tab2_btn_refresh)
        self.page8_tab2_select_status_train.clicked.connect(self.func_page8_tab2_btn_refresh)

        # Tab 3
        self.page8_tab3_table_stations = self.page8.page3_table_trains
        self.page8_tab3_btn_refresh = self.page8.page3_btn_refresh

        self.page8_tab3_btn_refresh.clicked.connect(self.func_page8_tab3_btn_refresh)

        # Page 9
        # Tab 1
        self.page9_tab1_label_for_fio = self.page9.page1_label_for_fio
        self.page9_tab1_btn_refresh = self.page9.page1_btn_refresh
        self.page9_tab1_edit_fio_name = self.page9.page1_edit_fio_name
        self.page9_tab1_edit_fio_famalt = self.page9.page1_edit_fio_famalt
        self.page9_tab1_btn_edit_fio = self.page9.page1_btn_edit_fio
        self.page9_tab1_edit_birthdate = self.page9.page1_edit_birthdate
        self.page9_tab1_btn_edit_birthdate = self.page9.page1_btn_edit_birthdate
        self.page9_tab1_edit_number_phone = self.page9.page1_edit_number_phone
        self.page9_tab1_btn_edit_number_phone = self.page9.page1_btn_edit_number_phone
        self.page9_tab1_edit_email = self.page9.page1_edit_email
        self.page9_tab1_btn_edit_email = self.page9.page1_btn_edit_email
        self.page9_tab1_edit_type_document_select = self.page9.page1_edit_type_document_select
        self.page9_tab1_edit_type_document_number = self.page9.page1_edit_type_document_number
        self.page9_tab1_btn_edit_type_document = self.page9.page1_btn_edit_type_document

        self.page9_tab1_btn_edit_birthdate.clicked.connect(self.func_page9_tab1_edit_birthdate)
        self.page9_tab1_btn_edit_email.clicked.connect(self.func_page9_tab1_edit_email)
        self.page9_tab1_btn_edit_fio.clicked.connect(self.func_page9_tab1_edit_fio)
        self.page9_tab1_btn_edit_number_phone.clicked.connect(self.func_page9_tab1_edit_number_phone)
        self.page9_tab1_btn_edit_type_document.clicked.connect(self.func_page9_tab1_edit_type_document)
        self.page9_tab1_btn_refresh.clicked.connect(self.func_page9_tab1_btn_refresh)

        # Tab 2
        self.page9_tab2_table_routes = self.page9.page2_table_routes
        self.page9_tab2_btn_refresh = self.page9.page2_btn_refresh
        self.page9_tab2_select_sort_start = self.page9.page2_select_sort_start
        self.page9_tab2_select_sort_end = self.page9.page2_select_sort_end
        self.page9_tab2_select_sort_type_train = self.page9.page2_select_sort_type_train

        self.page9_tab2_select_sort_start.currentTextChanged.connect(self.func_page9_tab2_select_st)
        self.page9_tab2_select_sort_end.currentTextChanged.connect(self.func_page9_tab2_select_st)
        self.page9_tab2_btn_refresh.clicked.connect(self.func_page9_tab2_btn_refresh)
        self.page9_tab2_table_routes.clicked.connect(self.func_page9_tab3_select_in_table)
        self.page9_tab2_select_sort_type_train.currentTextChanged.connect(self.func_page9_tab2_select_st)

        # Tab 3
        self.page9_tab3_select_route = self.page9.page3_select_route
        self.page9_tab3_label_station_start = self.page9.page3_label_station_start
        self.page9_tab3_label_station_end = self.page9.page3_label_station_end
        self.page9_tab3_label_train = self.page9.page3_label_train
        self.page9_tab3_select_place = self.page9.page3_select_place
        self.page9_tab3_label_wagon_and_place = self.page9.page3_label_wagon_and_place
        self.page9_tab3_label_price = self.page9.page3_label_price
        self.page9_tab3_btn_buy = self.page9.page3_btn_buy

        self.page9_tab3_btn_buy.clicked.connect(self.func_page9_tab3_buy_ticket)
        self.page9_tab3_select_route.currentTextChanged.connect(self.func_page9_tab3_select_route)
        self.page9_tab3_select_place.textChanged.connect(self.func_page9_tab3_select_place)

        self.page9_tab = self.page9.tab

        # Tab 4
        self.page9_tab4_btn_refresh = self.page9.page3_btn_refresh
        self.page9_tab4_table_tickets = self.page9.page3_table_tickets

        self.page9_tab4_btn_refresh.clicked.connect(self.func_page9_tab4_refresh)

        
        self.list_stations = []
        self.list_type_platform = []
        self.list_routes = []
        self.list_stops_route = []
        self.list_trains = []
        self.list_tickets = []
        self.list_staffs = []
        self.list_type_train = []
        self.list_type_document = []
        self.list_staff_position = []
        self.list_users = []
        self.page7_tab4_current_ticket = ""
        self.page7_tab5_current_staff = ""
        self.page7_tab6_current_user = ""
        self.page7_tab3_url_img = ""
        self.page7_tab3_url_img_check = False
        self.login = ""
        self.password = ""
        self.id = ""
        self.page9_my_tickets = []
        self.p_id = ""

        layout = QVBoxLayout()
        layout.addWidget(self.stacked_widget)
        
        central_widget = QWidget()
        central_widget.setLayout(layout)
        self.setCentralWidget(central_widget)
        logging.info("Все элементы интерфейса успешно загружены")
    
    # Page 1
    def func_page1_btn_signin(self):
        login = self.page1_lineEdit_login.text()
        password = self.page1_lineEdit_password.text()
        if login == "" or password == "":
            self.page1_label_for_error.setText("Заполните все поля")
            if login == "":
                self.page1_lineEdit_login.setStyleSheet("""#lineEdit_login{
border: 2px solid red;
border-radius: 10px;
}
#lineEdit_login:hover{
background-color: rgb(222, 222, 222);
}""")
            else:
                self.page1_lineEdit_login.setStyleSheet("""#lineEdit_login{
border: 2px solid black;
border-radius: 10px;
}
#lineEdit_login:hover{
background-color: rgb(222, 222, 222);
}""")
            if password == "":
                self.page1_lineEdit_password.setStyleSheet("""#lineEdit_password{
border: 2px solid red;
border-radius: 10px;
}
#lineEdit_password:hover{
background-color: rgb(222, 222, 222);
}""")
            else:
                self.page1_lineEdit_password.setStyleSheet("""#lineEdit_password{
border: 2px solid black;
border-radius: 10px;
}
#lineEdit_password:hover{
background-color: rgb(222, 222, 222);
}""")
        else:
            self.page1_lineEdit_login.setStyleSheet("""#lineEdit_login{
border: 2px solid black;
border-radius: 10px;
}
#lineEdit_login:hover{
background-color: rgb(222, 222, 222);
}""")
            self.page1_lineEdit_password.setStyleSheet("""#lineEdit_password{
border: 2px solid black;
border-radius: 10px;
}
#lineEdit_password:hover{
background-color: rgb(222, 222, 222);
}""")
            self.page1_label_for_error.setText("")
            ls = db.authorization(login, password)
            if len(ls) != 0:
                if ls[0] == 0:
                    self.page1_label_for_error.setText("Произошла ошибка на сервере")
                    logging.error("Произошла ошибка на сервере!")
                elif len(ls[0]) == 2:
                    self.type_user = ls[0][1]
                    self.login = login
                    self.password = password
                    self.open_captcha()
                    self.page1_label_for_error.setText("")
                    logging.info("Успешная авторизация пользователя")
            else:
                self.page1_label_for_error.setText("Неправильный логин или пароль")
                logging.error("Неправильный логин или пароль")

    def func_succes_signin(self):
        try:
            if self.type_user == "admin":
                self.stacked_widget.setCurrentIndex(6)
                self.func_page7_btn_refresh()
                self.func_page7_tab2_btn_refresh()
                self.func_page7_tab3_btn_refresh()
                self.func_page7_tab4_btn_refresh()
                self.func_page7_tab5_btn_refresh()
                self.func_page7_tab6_bnt_refresh()
            elif self.type_user == "staff":
                check = bool(db.get_ver_staff(self.login, self.password))
                if check:
                    self.id = db.get_id_user(self.login, self.password)
                    self.func_page8_tab1_btn_refresh()
                    self.func_page8_tab2_btn_refresh()
                    self.func_page8_tab3_btn_refresh()
                    self.stacked_widget.setCurrentIndex(7)
                else:
                    self.page4_label_for_error.setText("Ожидайте подтверждение администратора")
                    self.stacked_widget.setCurrentIndex(3)
            elif self.type_user == "user":
                self.id = db.get_id_user(self.login, self.password)
                self.func_page9_tab1_btn_refresh()
                self.func_page9_tab2_btn_refresh()
                self.func_page9_tab3_refresh()
                self.func_page9_tab4_refresh()
                self.stacked_widget.setCurrentIndex(8)
        except Exception as e:
            logging.error(f"Ошибка: {e}")

    def func_page1_btn_signup(self):
        self.page1_label_for_error.setText("")
        self.stacked_widget.setCurrentIndex(1)

    # Page 2
    def func_page2_btn_user(self):
        self.stacked_widget.setCurrentIndex(4)
    
    def func_page2_btn_staff(self):
        self.list_staff_position = db.get_staff_positions()
        self.list_type_document = db.get_types_document()
        for i in self.list_staff_position:
            self.page3_comboBox_staff_position.addItem(i[1])
        for i in self.list_type_document:
            self.page3_comboBox_type_document.addItem(i[1])
        
        self.stacked_widget.setCurrentIndex(2)
    
    def func_page2_btn_return(self):
        self.stacked_widget.setCurrentIndex(0)

    # Page 3
    def func_page3_btn_return(self):
        self.stacked_widget.setCurrentIndex(1)
    
    def func_page3_btn_signup(self):
        login = self.page3_lineEdit_login.text()
        password = self.page3_lineEdit_password.text()
        password_check = self.page3_lineEdit_password_check.text()
        firstname = self.page3_lineEdit_firstname.text()
        lastname = self.page3_lineEdit_lastname.text()
        phone_number = self.page3_lineEdit_number_phone.text()
        document_number = self.page3_lineEdit_number_document.text()
        type_document = self.page3_comboBox_type_document.currentText()
        staff_position = self.page3_comboBox_staff_position.currentText() 

        if login == "":
            self.page3_lineEdit_login.setStyleSheet("""#lineEdit_login{
border: 2px solid red;
border-radius: 10px;
}
#lineEdit_login:hover{
background-color: rgb(222, 222, 222);
}""")
            self.page3_label_for_error.setText("Заполните все необходимые данные \nдля регистрации")
            logging.error("Не заполнено поле логина")
        else:
            self.page3_lineEdit_login.setStyleSheet("""#lineEdit_login{
border: 2px solid black;
border-radius: 10px;
}
#lineEdit_login:hover{
background-color: rgb(222, 222, 222);
}""")
            self.page3_label_for_error.setText("")          

        if password == "":
            self.page3_lineEdit_password.setStyleSheet("""#lineEdit_password{
border: 2px solid red;
border-radius: 10px;
}
#lineEdit_password:hover{
background-color: rgb(222, 222, 222);
}""")
            self.page3_label_for_error.setText("Заполните все необходимые данные \nдля регистрации")
            logging.error("Не заполнено поле пароля")
        else:
            self.page3_lineEdit_password.setStyleSheet("""#lineEdit_password{
border: 2px solid black;
border-radius: 10px;
}
#lineEdit_password:hover{
background-color: rgb(222, 222, 222);
}""")
            self.page3_label_for_error.setText("")
            
        if password_check == "":
            self.page3_lineEdit_password_check.setStyleSheet("""#lineEdit_password_check{
border: 2px solid red;
border-radius: 10px;
}
#lineEdit_password_check:hover{
background-color: rgb(222, 222, 222);
}""")
            self.page3_label_for_error.setText("Заполните все необходимые данные \nдля регистрации")
            logging.error("Не заполнено поле повторного пароля")
        else:
            self.page3_lineEdit_password_check.setStyleSheet("""#lineEdit_password_check{
border: 2px solid black;
border-radius: 10px;
}
#lineEdit_password_check:hover{
background-color: rgb(222, 222, 222);
}""")
            self.page3_label_for_error.setText("")
            
        if firstname == "":
            self.page3_lineEdit_firstname.setStyleSheet("""#lineEdit_firstname{
border: 2px solid red;
border-radius: 10px;
}
#lineEdit_firstname:hover{
background-color: rgb(222, 222, 222);
}""")
            self.page3_label_for_error.setText("Заполните все необходимые данные \nдля регистрации")
            logging.error("Не заполнено поле имени")
        else:
            self.page3_lineEdit_firstname.setStyleSheet("""#lineEdit_firstname{
border: 2px solid black;
border-radius: 10px;
}
#lineEdit_firstname:hover{
background-color: rgb(222, 222, 222);
}""")
            self.page3_label_for_error.setText("")
            
        if lastname == "":
            self.page3_lineEdit_lastname.setStyleSheet("""#lineEdit_lastname{
border: 2px solid red;
border-radius: 10px;
}
#lineEdit_lastname:hover{
background-color: rgb(222, 222, 222);
}""")
            self.page3_label_for_error.setText("Заполните все необходимые данные \nдля регистрации")
            logging.error("Не заполнено поле фамилии")
        else:
            self.page3_lineEdit_lastname.setStyleSheet("""#lineEdit_lastname{
border: 2px solid black;
border-radius: 10px;
}
#lineEdit_lastname:hover{
background-color: rgb(222, 222, 222);
}""")
            self.page3_label_for_error.setText("")
            
        if phone_number == "":
            self.page3_lineEdit_number_phone.setStyleSheet("""#lineEdit_number_phone{
border: 2px solid red;
border-radius: 10px;
}
#lineEdit_number_phone:hover{
background-color: rgb(222, 222, 222);
}""")
            self.page3_label_for_error.setText("Заполните все необходимые данные \nдля регистрации")
            logging.error("Не заполнено поле номера телефона")
        else:
            self.page3_lineEdit_number_phone.setStyleSheet("""#lineEdit_number_phone{
border: 2px solid black;
border-radius: 10px;
}
#lineEdit_number_phone:hover{
background-color: rgb(222, 222, 222);
}""")
            self.page3_label_for_error.setText("")
            
        if document_number == "":
            self.page3_lineEdit_number_document.setStyleSheet("""#lineEdit_number_document{
border: 2px solid red;
border-radius: 10px;
}
#lineEdit_number_document:hover{
background-color: rgb(222, 222, 222);
}""")
            self.page3_label_for_error.setText("Заполните все необходимые данные \nдля регистрации")
            logging.error("Не заполнено поле номера документа")
        else:
            self.page3_lineEdit_number_document.setStyleSheet("""#lineEdit_number_document{
border: 2px solid black;
border-radius: 10px;
}
#lineEdit_number_document:hover{
background-color: rgb(222, 222, 222);
}""")
            self.page3_label_for_error.setText("")
            
        if type_document == "Выберите тип документа":
            self.page3_comboBox_type_document.setStyleSheet("""#comboBox_type_document{
border: 2px solid red;
border-radius: 10px;
}
#comboBox_type_document:hover{
background-color: rgb(222, 222, 222);
}""")
            self.page3_label_for_error.setText("Заполните все необходимые данные \nдля регистрации")
            logging.error("Не выбран документ")
        else:
            self.page3_comboBox_type_document.setStyleSheet("""#comboBox_type_document{
border: 2px solid black;
border-radius: 10px;
}
#comboBox_type_document:hover{
background-color: rgb(222, 222, 222);
}""")
            self.page3_label_for_error.setText("")
            
        if staff_position == "Выберите свою должность":
            self.page3_comboBox_staff_position.setStyleSheet("""#comboBox_staff_position{
border: 2px solid red;
border-radius: 10px;
}
#comboBox_staff_position:hover{
background-color: rgb(222, 222, 222);
}""")
            self.page3_label_for_error.setText("Заполните все необходимые данные \nдля регистрации")
            logging.error("Не выбрана должность")
        else:
            self.page3_comboBox_staff_position.setStyleSheet("""#comboBox_staff_position{
border: 2px solid black;
border-radius: 10px;
}
#comboBox_staff_position:hover{
background-color: rgb(222, 222, 222);
}""")
            self.page3_label_for_error.setText("")
            
        if password != password_check:
            self.page3_label_for_error.setText("Пароли не совпадают")
            logging.error("Пароли не совпадают")
            self.page3_lineEdit_password_check.setStyleSheet("""#lineEdit_password_check{
border: 2px solid red;
border-radius: 10px;
}
#lineEdit_password_check:hover{
background-color: rgb(222, 222, 222);
}""")

        if password == password_check and login != "" and password != ""and password_check != ""and firstname != "" and lastname != "" and phone_number != "" and document_number != "" and type_document != "Выберите тип документа" and staff_position != "Выберите свою должность":
            self.page3_lineEdit_login.setStyleSheet("""#lineEdit_login{
border: 2px solid black;
border-radius: 10px;
}
#lineEdit_login:hover{
background-color: rgb(222, 222, 222);
}""")
            self.page3_lineEdit_password.setStyleSheet("""#lineEdit_password{
            border: 2px solid rblack
            border-radius: 10px;
            }
            #lineEdit_password:hover{
            background-color: rgb(222, 222, 222);
            }""")
            self.page3_lineEdit_password_check.setStyleSheet("""#lineEdit_password_check{
            border: 2px solid rblack
            border-radius: 10px;
            }
            #lineEdit_password_check:hover{
            background-color: rgb(222, 222, 222);
            }""")
            self.page3_lineEdit_firstname.setStyleSheet("""#lineEdit_firstname{
            border: 2px solid rblack
            border-radius: 10px;
            }
            #lineEdit_firstname:hover{
            background-color: rgb(222, 222, 222);
            }""")
            self.page3_lineEdit_lastname.setStyleSheet("""#lineEdit_lastname{
            border: 2px solid rblack
            border-radius: 10px;
            }
            #lineEdit_lastname:hover{
            background-color: rgb(222, 222, 222);
            }""")
            self.page3_lineEdit_number_phone.setStyleSheet("""#lineEdit_number_phone{
            border: 2px solid rblack
            border-radius: 10px;
            }
            #lineEdit_number_phone:hover{
            background-color: rgb(222, 222, 222);
            }""")
            self.page3_lineEdit_number_document.setStyleSheet("""#lineEdit_number_document{
            border: 2px solid rblack
            border-radius: 10px;
            }
            #lineEdit_number_document:hover{
            background-color: rgb(222, 222, 222);
            }""")
            self.page3_comboBox_type_document.setStyleSheet("""#comboBox_type_document{
            border: 2px solid rblack
            border-radius: 10px;
            }
            #comboBox_type_document:hover{
            background-color: rgb(222, 222, 222);
            }""")
            self.page3_comboBox_staff_position.setStyleSheet("""#comboBox_staff_position{
            border: 2px solid rblack
            border-radius: 10px;
            }
            #comboBox_staff_position:hover{
            background-color: rgb(222, 222, 222);
            }""")
            self.page3_label_for_error.setText("")
            
            for i in self.list_staff_position:
                if i[1] == staff_position:
                    staff_position = i[0]
            for i in self.list_type_document:
                if i[1] == type_document:
                    type_document = i[0]
            if db.registration_staff(login, password, firstname, lastname, phone_number, document_number, type_document, staff_position):
                self.page4_label_for_error.setText("Регистрация прошла успешно\nОжидайте подтвержднние администратора")
                logging.info("Успешная регимтрация сотрудника")
                self.stacked_widget.setCurrentIndex(3)
            else:
                self.page4_label_for_error.setText("Произошла ошибка\nпопробуйте позже")
                logging.error("Произошла ошибка на сервере")
                self.stacked_widget.setCurrentIndex(3)

    # Page 4
    def func_page4_btn_signup(self):
        self.stacked_widget.setCurrentIndex(0)

    # Page 5
    def func_page5_btn_return(self):
        self.stacked_widget.setCurrentIndex(1)
    
    def func_page5_btn_signup(self):
        login = self.page5_lineEdit_login.text()
        password = self.page5_lineEdit_password.text()
        password_check  = self.page5_lineEdit_password_check.text()
        firstname = self.page5_lineEdit_firstname.text()
        lastname = self.page5_lineEdit_lastname.text()
        phone_number = self.page5_lineEdit_number_phone.text()
        
        if login == "":
            self.page5_lineEdit_login.setStyleSheet("""#lineEdit_login{
border: 2px solid red;
border-radius: 10px;
}
#lineEdit_login:hover{
background-color: rgb(222, 222, 222);
}""")
            self.page5_label_for_error.setText("Заполните все необходимые данные \nдля регистрации")
            logging.error("Не заполнено поле логина")
        else:
            self.page5_lineEdit_login.setStyleSheet("""#lineEdit_login{
border: 2px solid black;
border-radius: 10px;
}
#lineEdit_login:hover{
background-color: rgb(222, 222, 222);
}""")
            self.page5_label_for_error.setText("")
        
        if password == "":
            self.page5_lineEdit_password.setStyleSheet("""#lineEdit_password{
border: 2px solid red;
border-radius: 10px;
}
#lineEdit_password:hover{
background-color: rgb(222, 222, 222);
}""")
            self.page5_label_for_error.setText("Заполните все необходимые данные \nдля регистрации")
            logging.error("Не заполнено поле пароля")
        else:
            self.page5_lineEdit_password.setStyleSheet("""#lineEdit_password{
border: 2px solid black;
border-radius: 10px;
}
#lineEdit_password:hover{
background-color: rgb(222, 222, 222);
}""")
            self.page5_label_for_error.setText("")
        
        if password_check == "":
            self.page5_lineEdit_password_check.setStyleSheet("""#lineEdit_password_check{
border: 2px solid red;
border-radius: 10px;
}
#lineEdit_password_check:hover{
background-color: rgb(222, 222, 222);
}""")
            self.page5_label_for_error.setText("Заполните все необходимые данные \nдля регистрации")
            logging.error("Не заполнено поле проверки пароля")
        else:
            self.page5_lineEdit_password_check.setStyleSheet("""#lineEdit_password_check{
border: 2px solid black;
border-radius: 10px;
}
#lineEdit_password_check:hover{
background-color: rgb(222, 222, 222);
}""")
            self.page5_label_for_error.setText("")
        
        if firstname == "":
            self.page5_lineEdit_firstname.setStyleSheet("""#lineEdit_firstname{
border: 2px solid red;
border-radius: 10px;
}
#lineEdit_firstname:hover{
background-color: rgb(222, 222, 222);
}""")
            self.page5_label_for_error.setText("Заполните все необходимые данные \nдля регистрации")
            logging.error("Не заполнено поле имени")
        else:
            self.page5_lineEdit_firstname.setStyleSheet("""#lineEdit_firstname{
border: 2px solid black;
border-radius: 10px;
}
#lineEdit_firstname:hover{
background-color: rgb(222, 222, 222);
}""")
            self.page5_label_for_error.setText("")
        
        if lastname == "":
            self.page5_lineEdit_lastname.setStyleSheet("""#lineEdit_lastname{
border: 2px solid red;
border-radius: 10px;
}
#lineEdit_lastname:hover{
background-color: rgb(222, 222, 222);
}""")
            self.page5_label_for_error.setText("Заполните все необходимые данные \nдля регистрации")
            logging.error("Не заполнено поле фамилии")
        else:
            self.page5_lineEdit_lastname.setStyleSheet("""#lineEdit_lastname{
border: 2px solid black;
border-radius: 10px;
}
#lineEdit_lastname:hover{
background-color: rgb(222, 222, 222);
}""")
            self.page5_label_for_error.setText("")
        
        if phone_number == "":
            self.page5_lineEdit_number_phone.setStyleSheet("""#lineEdit_number_phone{
border: 2px solid red;
border-radius: 10px;
}
#lineEdit_number_phone:hover{
background-color: rgb(222, 222, 222);
}""")
            self.page5_label_for_error.setText("Заполните все необходимые данные \nдля регистрации")
            logging.error("Не заполнено поле для номера телефона")
        else:
            self.page5_lineEdit_number_phone.setStyleSheet("""#lineEdit_number_phone{
border: 2px solid black;
border-radius: 10px;
}
#lineEdit_number_phone:hover{
background-color: rgb(222, 222, 222);
}""")
            self.page5_label_for_error.setText("")
        
        if password != password_check:
            self.page5_label_for_error.setText("Пароли не совпадают")
            logging.error("Пароли не совпадают")
            self.page5_lineEdit_password_check.setStyleSheet("""#lineEdit_password_check{
border: 2px solid red;
border-radius: 10px;
}
#lineEdit_password_check:hover{
background-color: rgb(222, 222, 222);
}""")

        if login != "" and password != "" and password_check != "" and firstname != "" and lastname != "" and phone_number != "" and password == password_check:
            self.page5_lineEdit_login.setStyleSheet("""#lineEdit_login{
            border: 2px solid black;
            border-radius: 10px;
            }
            #lineEdit_login:hover{
            background-color: rgb(222, 222, 222);
            }""")
            self.page5_lineEdit_password.setStyleSheet("""#lineEdit_password{
            border: 2px solid black;
            border-radius: 10px;
            }
            #lineEdit_password:hover{
            background-color: rgb(222, 222, 222);
            }""")
            self.page5_lineEdit_password_check.setStyleSheet("""#lineEdit_password_check{
            border: 2px solid black;
            border-radius: 10px;
            }
            #lineEdit_password_check:hover{
            background-color: rgb(222, 222, 222);
            }""")
            self.page5_lineEdit_firstname.setStyleSheet("""#lineEdit_firstname{
            border: 2px solid black;
            border-radius: 10px;
            }
            #lineEdit_firstname:hover{
            background-color: rgb(222, 222, 222);
            }""")
            self.page5_lineEdit_lastname.setStyleSheet("""#lineEdit_lastname{
            border: 2px solid black;
            border-radius: 10px;
            }
            #lineEdit_lastname:hover{
            background-color: rgb(222, 222, 222);
            }""")
            self.page5_lineEdit_number_phone.setStyleSheet("""#lineEdit_number_phone{
            border: 2px solid black;
            border-radius: 10px;
            }
            #lineEdit_number_phone:hover{
            background-color: rgb(222, 222, 222);
            }""")
            
            if db.registration_user(login, password, firstname, lastname, phone_number):
                self.page6_label_for_error.setText("Успешная регистрация")
                logging.error("Успешная регистрация пользователя")
                self.stacked_widget.setCurrentIndex(5)
            else:
                self.page6_label_for_error.setText("Произошла ошибка\nпопробуйте позже")
                logging.error("Произошла ошибка в БД")
                self.stacked_widget.setCurrentIndex(5)

    # Page 6
    def func_page6_btn_signup(self):
        self.stacked_widget.setCurrentIndex(0)

    # Page 7
    # Tab 1
    def func_page7_btn_refresh(self):
        try:
            self.list_stations = db.get_stations()
            self.list_type_platform = db.get_type_platforms()
            self.page7_station_label_for_error.setText("")
            self.page7_platform_label_for_error.setText("")

            self.page7_combobox_station_delete.clear()
            self.page7_combobox_station_platform.clear()
            self.page7_stations_table.setRowCount(0)
            for i in self.list_stations:
                row = self.page7_stations_table.rowCount()
                self.page7_stations_table.setRowCount(row + 1)
                self.page7_stations_table.setItem(row, 0, QTableWidgetItem(i[1]))
                self.page7_stations_table.setItem(row, 1, QTableWidgetItem(i[2]))
                self.page7_stations_table.setItem(row, 2, QTableWidgetItem(i[3]))
                self.page7_stations_table.setItem(row, 3, QTableWidgetItem(i[4]))
                self.page7_stations_table.setItem(row, 4, QTableWidgetItem(str(i[5])))

                self.page7_combobox_station_delete.addItem(i[1])
                self.page7_combobox_station_platform.addItem(i[1])
            
            self.page7_combobox_select_type_platform.clear()
            for i in self.list_type_platform:
                self.page7_combobox_select_type_platform.addItem(i[1])
            logging.info("Страница станций успешно загружена")
            
        except Exception as e:
            print(e)
            logging.error(f"Ошибка: {e}")

    def func_page7_btn_delete_station(self):
        if self.message_question("Вы уверены, что хотите удалить станцию?"):
            current_station = self.page7_combobox_station_delete.currentText()
            for i in self.list_stations:
                if current_station == i[1]:
                    db.delete_station(i[0])
                    self.func_page7_btn_refresh()
                    self.message_info("Станция успешно удалена!")
                    logging.info("Станция успешно удалена")

    def func_page7_btn_create_station(self):
        name = self.page7_lineedit_station_name.text()
        city = self.page7_lineedit_station_city.text()
        region = self.page7_lineedit_station_region.text()
        country = self.page7_lineedit_station_country.text()
        if name == '' or city == '' or region == '' or country == '':
            self.message_warning("Необходимо заполнить все поля!")
            logging.error("Не заполнены все поля!")

        if name == '':
            self.page7_lineedit_station_name.setStyleSheet("border: 2px solid red")
        else:
            self.page7_lineedit_station_name.setStyleSheet("")
        
        if city == '':
            self.page7_lineedit_station_city.setStyleSheet("border: 2px solid red")
        else:
            self.page7_lineedit_station_city.setStyleSheet("")
        
        if region == '':
            self.page7_lineedit_station_region.setStyleSheet("border: 2px solid red")
        else:
            self.page7_lineedit_station_region.setStyleSheet("")
        
        if country == '':
            self.page7_lineedit_station_country.setStyleSheet("border: 2px solid red")
        else:
            self.page7_lineedit_station_country.setStyleSheet("")
            
        if  name != '' and city != '' and region != '' and country != '':
            db.create_station(name, city, region, country)
            self.func_page7_btn_refresh()
            self.page7_lineedit_station_name.setText("")
            self.page7_lineedit_station_city.setText("")
            self.page7_lineedit_station_region.setText("")
            self.page7_lineedit_station_country.setText("")
            self.message_info("Станция успешно добавлена!")
            logging.info("Успешное добаление новой станции")

    def func_page7_btn_create_type_platform(self):
        name = self.page7_lineedit_name_new_type_platform.text()
        if name == "":
            self.message_warning("Необходимо заполнить все поля!")
            logging.error("Не заполнены все поля!")
            self.page7_lineedit_name_new_type_platform.setStyleSheet("border: 2px solid red")
        else:
            self.page7_lineedit_name_new_type_platform.setStyleSheet("")
            db.create_type_platform(name)
            self.func_page7_btn_refresh()
            self.page7_lineedit_name_new_type_platform.setText("")
            self.message_info("Новый тип платформы успешно добавлен!")
            logging.info("Новый тип платформы успешно добавлен")

    def func_page7_btn_add_platform_station(self):
        station = self.page7_combobox_station_platform.currentText()
        for i in self.list_stations:
            if station == i[1]:
                station_id = i[0]
        type_platform = self.page7_combobox_select_type_platform.currentText()
        for i in self.list_type_platform:
            if type_platform == i[1]:
                type_platform_id = i[0]
        number_platform = self.page7_lineedit_number_platform.text()
        len_playform = self.page7_lineedit_len_platform.text()

        if number_platform == "" or len_playform == "":
            self.message_warning("Необходимо заполнить все поля!")
            logging.error("Не заполнены все поля!")

        if number_platform == "":
            self.page7_lineedit_number_platform.setStyleSheet("border: 2px solid red")
        else:
            self.page7_lineedit_number_platform.setStyleSheet("")
        
        if len_playform == "":
            self.page7_lineedit_len_platform.setStyleSheet("border: 2px solid red")
        else:
            self.page7_lineedit_len_platform.setStyleSheet("")

        if number_platform != "" and len_playform != "":
            db.create_platform(station_id, number_platform, type_platform_id, len_playform)
            self.func_page7_btn_refresh()
            self.page7_lineedit_number_platform.setText("")
            self.page7_lineedit_len_platform.setText("")
            self.message_info("Новая платформа успешно добавлена!")
            logging.info("Новая платформа успешно добавлена")

    def func_page7_btn_edit_table(self):
        self.page7_stacked_widget.setCurrentIndex(1)

    def func_page7_btn_edit_table_ready(self):
        self.page7_stacked_widget.setCurrentIndex(0)

    # Tab 2
    def func_page7_tab2_btn_refresh(self):
        self.list_routes = db.get_routes()
        self.list_stations = db.get_stations()

        self.page7_tab2_route_edit_select.clear()
        self.page7_tab2_add_stop_route_route.clear()
        self.page7_tab2_delete_stop_route_route.clear()
        self.page7_tab2_route_delete.clear()
        self.page7_tab2_table_routes.setRowCount(0)
        for i in self.list_routes:
            row = self.page7_tab2_table_routes.rowCount()
            self.page7_tab2_table_routes.setRowCount(row + 1)
            self.page7_tab2_table_routes.setItem(row, 0, QTableWidgetItem(i[1]))
            self.page7_tab2_table_routes.setItem(row, 1, QTableWidgetItem(i[2]))
            self.page7_tab2_table_routes.setItem(row, 2, QTableWidgetItem(i[3]))
            self.page7_tab2_table_routes.setItem(row, 3, QTableWidgetItem(str(i[4])))

            self.page7_tab2_route_edit_select.addItem(i[1])
            self.page7_tab2_add_stop_route_route.addItem(i[1])
            self.page7_tab2_delete_stop_route_route.addItem(i[1])
            self.page7_tab2_route_delete.addItem(i[1])

        self.page7_tab2_route_add_start_station.clear()
        self.page7_tab2_route_add_end_station.clear()
        self.page7_tab2_add_stop_route_station.clear()
        for i in self.list_stations:
            self.page7_tab2_route_add_start_station.addItem(i[1])
            self.page7_tab2_route_add_end_station.addItem(i[1])
            self.page7_tab2_add_stop_route_station.addItem(i[1])
        logging.info("Успешная загрузка страницы маршрутов")

    def func_page7_tab2_select_route_in_table(self):
        selected_items = self.page7_tab2_table_routes.selectedItems()
        if selected_items:
            item = selected_items[0]
            row = item.row()
            data = self.page7_tab2_table_routes.item(row, 0)
            for i in self.list_routes:
                if i[1] == data.text():
                    self.func_page7_tab2_fill_table_stop_route(i[0])
                    logging.info("Маршрут выбран")

    def func_page7_tab2_fill_table_stop_route(self, id):
        list_stop_route = db.get_stop_routes(id)

        self.page7_tab2_table_stops_routes.setRowCount(0)
        for i in list_stop_route:
            row = self.page7_tab2_table_stops_routes.rowCount()
            self.page7_tab2_table_stops_routes.setRowCount(row + 1)
            self.page7_tab2_table_stops_routes.setItem(row, 0, QTableWidgetItem(i[5]))
            self.page7_tab2_table_stops_routes.setItem(row, 1, QTableWidgetItem(str(i[3])))
            self.page7_tab2_table_stops_routes.setItem(row, 2, QTableWidgetItem(str(i[4])))
        logging.info("Таблица с остановками успешно заполнена!")

    def func_page7_tab2_add_new_route(self):
        name = self.page7_tab2_route_add_name.text()
        st_start = self.page7_tab2_route_add_start_station.currentText()
        st_end = self.page7_tab2_route_add_end_station.currentText()
        distance = self.page7_tab2_route_add_distance.text()

        for i in self.list_stations:
            if i[1] == st_start:
                st_start = i[0]
            elif i[1] == st_end:
                st_end = i[0]

        if name == "" or distance == "":
            self.message_warning("Необходимо заполнить все поля!")
            logging.error("Не заполнены все поля!")
        
        if name == "":
            self.page7_tab2_route_add_name.setStyleSheet("border: 2px solid red")
        else:
            self.page7_tab2_route_add_name.setStyleSheet("")

        if distance == "":
            self.page7_tab2_route_add_distance.setStyleSheet("border: 2px solid red")
        else:
             self.page7_tab2_route_add_distance.setStyleSheet("")
            
        if name != "" and distance != "":
            db.add_route(name, st_start, st_end, distance)
            self.func_page7_tab2_btn_refresh()
            self.page7_tab2_route_add_name.setText("")
            self.page7_tab2_route_add_distance.setText("")
            self.message_info("Новый маршрут успешно добавлен!")
            logging.info("Новый маршрут успешно добавлен")

    def func_page7_tab2_add_stop_route(self):
        route = self.page7_tab2_add_stop_route_route.currentText()
        station = self.page7_tab2_add_stop_route_station.currentText()
        time_first = self.page7_tab2_add_stop_route_time_first.text()
        time_second = self.page7_tab2_add_stop_route_time_second.text()

        if route == "" or station == "" or time_first == "" or time_second == "":
            logging.error("Не заполнены все поля!")
        else: # 20250614 15:30:45
            time_first = time_first[6:10]+time_first[3:5]+time_first[0:2]+" "+time_first[11:]+":00"
            time_second = time_second[6:10]+time_second[3:5]+time_second[0:2]+" "+time_second[11:]+":00"
            for i in self.list_routes:
                if i[1] == route:
                    route = i[0]
            for i in self.list_stations:
                if i[1] == station:
                    station = i[0]

            db.add_stop_route(route, station, time_first, time_second)
            self.func_page7_tab2_btn_refresh()
            self.message_info("Остановка на маршрут успешно добавлена!")
            logging.info("Успешно добавлена остановка на маршрут")

    def func_page7_tab2_select_route_for_defele_stop(self, text):
        id = 0
        for i in self.list_routes:
            if i[1] == text:
                id = i[0]
        list_stop_route = db.get_stop_routes(id)
        self.page7_tab2_delete_stop_route_stopRoute.clear()
        for i in list_stop_route:
            self.page7_tab2_delete_stop_route_stopRoute.addItem(str(i[5]))

    def func_page7_tab2_delete_stop_route(self):
        if self.message_question("Вы уверены, что хотите удалить остановку?"):
            id_route = self.page7_tab2_delete_stop_route_route.currentText()
            id_stop_route = self.page7_tab2_delete_stop_route_stopRoute.currentText()
            for i in self.list_routes:
                if i[1] == id_route:
                    id_route = i[0] 
            for i in self.list_stations:
                if i[1] == id_stop_route:
                    id_stop_route = i[0]
            db.delete_stop_route(id_route, id_stop_route)
            self.func_page7_tab2_btn_refresh()
            self.message_info("Оставновка успешно удалена!")
            logging.info("Остановка успешно удалена")

    def func_page7_tab2_delete_route(self):
        if self.message_question("Вы уверены, что хотите удалить маршрут?"):
            id = self.page7_tab2_route_delete.currentText()
            for i in self.list_routes:
                if i[1] == id:
                    id = i[0]
            db.delete_route(id)
            self.func_page7_tab2_btn_refresh()
            self.message_info("Маршрут успешно удален!")
            logging.info("Маршрут успешно удален")

    def func_page7_tab2_edit_name_route(self):
        name = self.page7_tab2_route_edit_name.text()
        id = self.page7_tab2_route_edit_select.currentText() 
        for i in self.list_routes:
            if i[1] == id:
                id = i[0]
        
        if name == "":
            self.message_warning("Необходимо заполнить все поля!")
            logging.error("Не заполнены все поля!")
            self.page7_tab2_route_edit_name.setStyleSheet("border: 2px solid red")
        else:
            self.page7_tab2_route_edit_name.setStyleSheet("")
            db.edit_name_route(id, name)
            self.func_page7_tab2_btn_refresh()
            self.page7_tab2_route_edit_name.setText("")
            self.message_info("Название маршрута успешно изменено!")
            logging.info("Название маршрута успешно изменено")

    def func_page7_tab2_btn_edit_tables(self):
        self.page7_tab2_stacked_widget.setCurrentIndex(1)

    def func_page7_tab2_btn_edit_tables_ready(self):
        self.page7_tab2_stacked_widget.setCurrentIndex(0)

    # Tab 3
    def func_page7_tab3_btn_refresh(self):
        sort = self.page7_tab3_select_sort.currentIndex()
        self.list_trains = db.get_trains(sort)
        
        self.page7_tab3_table_trains.setRowCount(0)
        self.page7_tab3_edit_name_train_select_train.clear()
        self.page7_tab3_edit_train_count_wagons_select_train.clear()
        self.page7_tab3_edit_train_route_select_train.clear()
        self.page7_tab3_edit_train_status_select_train.clear()
        self.page7_tab3_delete_train_select_train.clear()
        self.page7_tab3_add_new_train_type.clear()
        self.page7_tab3_add_new_train_select_route.clear()
        self.page7_tab3_edit_train_route_select_route.clear()

        for i in self.list_trains:
            row = self.page7_tab3_table_trains.rowCount()
            self.page7_tab3_table_trains.setRowCount(row + 1)
            self.page7_tab3_table_trains.setItem(row, 0, QTableWidgetItem(i[1]))
            self.page7_tab3_table_trains.setItem(row, 1, QTableWidgetItem(i[2]))
            self.page7_tab3_table_trains.setItem(row, 2, QTableWidgetItem(i[3]))
            self.page7_tab3_table_trains.setItem(row, 3, QTableWidgetItem(str(i[4])))
            self.page7_tab3_table_trains.setItem(row, 4, QTableWidgetItem(i[5]))
            self.page7_tab3_table_trains.setItem(row, 5, QTableWidgetItem("Активный" if i[6] == True else "Не активный"))

            name_train = i[1] + " " + i[2]
            self.page7_tab3_edit_name_train_select_train.addItem(name_train)
            self.page7_tab3_edit_train_count_wagons_select_train.addItem(name_train)
            self.page7_tab3_edit_train_route_select_train.addItem(name_train)
            self.page7_tab3_edit_train_status_select_train.addItem(name_train)
            self.page7_tab3_delete_train_select_train.addItem(name_train)
        
        list_types_train = db.get_types_train()
        for i in list_types_train:
            self.page7_tab3_add_new_train_type.addItem(i[1])
        
        self.list_routes = db.get_routes()
        for i in self.list_routes:
            self.page7_tab3_add_new_train_select_route.addItem(i[1])
            self.page7_tab3_edit_train_route_select_route.addItem(i[1])

        pixmap = QPixmap(r"UI\type_train_imgs\default_img.png")
        self.page7_tab3_label_img.setPixmap(pixmap.scaled(81, 81, Qt.IgnoreAspectRatio, Qt.FastTransformation))
        logging.info("Страница с поездами успешно загружена")

    def func_page7_tab3_add_new_train(self):
        n_train = self.page7_tab3_add_new_train_number.text()
        name = self.page7_tab3_add_new_train_name.text()
        type = self.page7_tab3_add_new_train_type.currentText()
        n_wagons = self.page7_tab3_add_new_train_number_wagons.text()
        route = self.page7_tab3_add_new_train_select_route.currentText()

        for i in self.list_routes:
            if i[1] == route:
                route = i[0]
        list_type = db.get_types_train()
        for i in list_type:
            if i[1] == type:
                type = i[0]

        if n_train == "" or name == "" or type == "Выберите тип" or n_wagons == "" or route == "Выберите маршрут":
            self.message_warning("Необходимо заполнить все поля!")
            logging.error("Не заполнены все поля!")
        
        if n_train == "":
            self.page7_tab3_add_new_train_number.setStyleSheet("border: 2px solid red;")
        else:
            self.page7_tab3_add_new_train_number.setStyleSheet("")

        if name == "":
            self.page7_tab3_add_new_train_name.setStyleSheet("border: 2px solid red;")
        else:
            self.page7_tab3_add_new_train_name.setStyleSheet("")

        if type == "Выберите тип":
            self.page7_tab3_add_new_train_type.setStyleSheet("border: 2px solid red")
        else:
            self.page7_tab3_add_new_train_type.setStyleSheet("")

        if n_wagons == "":
            self.page7_tab3_add_new_train_number_wagons.setStyleSheet("border: 2px solid red")
        else:
            self.page7_tab3_add_new_train_number_wagons.setStyleSheet("")

        if route == "Выберите маршрут":
            self.page7_tab3_add_new_train_select_route.setStyleSheet("border: 2px solid red")
        else:
            self.page7_tab3_add_new_train_select_route.setStyleSheet("")

        if n_train != "" and name != "" and type != "Выберите тип" and n_wagons != "" and route != "Выберите маршрут":
            db.add_new_train(n_train, name, type, n_wagons, route)
            self.page7_tab3_add_new_train_number.setText("")
            self.page7_tab3_add_new_train_name.setText("")
            self.page7_tab3_add_new_train_number_wagons.setText("")
            self.func_page7_tab3_btn_refresh()
            self.message_info("Поезд успешно добавлен!")
            logging.info("Поезд успешно добавлен")

    def func_page7_tab3_add_new_type(self):
        name = self.page7_tab3_add_type_train_type.text()
        if name == "":
            self.message_warning("Необходимо заполнить все поля!")
            logging.error("Не заполнены все поля!")
            self.page7_tab3_add_type_train_type.setStyleSheet("border: 2px solid red")
        else:
            if self.page7_tab3_url_img_check:
                url = f"UI/type_train_imgs/{name}.png"
                shutil.copy(self.page7_tab3_url_img, url)
                db.add_new_type_train_with_img(name, url)
                self.page7_tab3_url_img_check = False
                self.func_page7_tab3_btn_refresh()
                self.page7_tab3_add_type_train_type.setStyleSheet("")
                self.page7_tab3_add_type_train_type.setText("")
                self.message_info("Новый тип успешно добавлен!")
                logging.info("Новый тип поезда успешно добавлен")
            else:
                db.add_new_type_train(name)
                self.func_page7_tab3_btn_refresh()
                self.page7_tab3_add_type_train_type.setStyleSheet("")
                self.page7_tab3_add_type_train_type.setText("")
                self.message_info("Новый тип успешно добавлен!")
                logging.info("Новый тип поезда успешно добавлен")

    def func_page7_tab3_delete_train(self):
        if self.message_question("Вы уверены, что хотите удалить поезд?"):
            id = ((self.page7_tab3_delete_train_select_train.currentText()).split())[0]
            for i in self.list_trains:
                if i[1] == id:
                    id = i[0]
            db.delete_train(id)
            self.func_page7_tab3_btn_refresh()
            logging.info("Поезд успешно удален")

    def func_page7_tab3_edit_status_train(self):
        id = ((self.page7_tab3_edit_train_status_select_train.currentText()).split())[0]
        stat = self.page7_tab3_edit_train_status_select_status.currentText()
        
        for i in self.list_trains:
            if i[1] == id:
                id = i[0]
        db.edit_status_train(id, 0 if stat == "Не активный" else 1)
        self.func_page7_tab3_btn_refresh()
        self.message_info("Статус поезда успешно изменен!")
        logging.info("Статус поезда успешно изменен")

    def func_page7_tab3_edit_name_train(self):
        id = ((self.page7_tab3_edit_name_train_select_train.currentText()).split())[0]
        name = self.page7_tab3_edit_name_train_new_name.text()
        if name == "":
            self.message_warning("Необходимо заполнить все поля!")
            logging.error("Не заполнены все поля!")
            self.page7_tab3_edit_name_train_new_name.setStyleSheet("border: 2px solid red")
        else:
            for i in self.list_trains:
                if i[1] == id:
                    id = i[0]
            db.edit_name_train(id, name)
            self.func_page7_tab3_btn_refresh()
            self.page7_tab3_edit_name_train_new_name.setStyleSheet("")
            self.page7_tab3_edit_name_train_new_name.setText("")
            self.message_info("Название поезда успешно изменено!")
            logging.info("Название поезда успешно изменено")

    def func_page7_tab3_edit_number_wagons_train(self):
        id = ((self.page7_tab3_edit_train_count_wagons_select_train.currentText()).split())[0]
        count = self.page7_tab3_edit_train_count_wagons_new_count.text()
        if count == "":
            self.message_warning("Необходимо заполнить все поля!")
            logging.error("Не заполнены все поля!")
            self.page7_tab3_edit_train_count_wagons_new_count.setStyleSheet("border: 2px solid red")
        else:
            for i in self.list_trains:
                if i[1] == id:
                    id = i[0]
            db.edit_number_wagons_train(id, count)
            self.func_page7_tab3_btn_refresh()
            self.page7_tab3_edit_train_count_wagons_new_count.setStyleSheet("")
            self.page7_tab3_edit_train_count_wagons_new_count.setText("")
            self.message_info("Число вагонов поезда успешно изменено!")
            logging.info("Число вагонов успешно изменено")

    def func_page7_tab3_edit_train_route(self):
        id = ((self.page7_tab3_edit_train_route_select_train.currentText()).split())[0]
        route = self.page7_tab3_edit_train_route_select_route.currentText()
        for i in self.list_routes:
            if i[1] == route:
                route = i[0]
        for i in self.list_trains:
                if i[1] == id:
                    id = i[0]
        db.edit_train_route(id, route)
        self.func_page7_tab3_btn_refresh()
        self.message_info("Маршрут поезда успешно изменен!")
        logging.info("Маршрут поезда успешно изменен")

    def func_page7_tab3_btn_edit_tables(self):
        self.page7_tab3_stacked_widget.setCurrentIndex(1)

    def func_page7_tab3_btn_edit_tables_ready(self):
        self.page7_tab3_stacked_widget.setCurrentIndex(0)

    def func_page7_tab3_upload_img(self):
        try:
            self.page7_tab3_url_img, _ = QFileDialog.getOpenFileName(
                self,
                'Выберите файл',
                '', 
                'Все файлы (*);;Изображения (*.png)'
            )
            pixmap = QPixmap(self.page7_tab3_url_img)
            self.page7_tab3_label_img.setPixmap(pixmap.scaled(81, 81, Qt.IgnoreAspectRatio, Qt.FastTransformation))
            self.page7_tab3_url_img_check = True
            self.message_info("Изображение успешно выбрано!")
            logging.info("Изображение успешно выбрано")
        except Exception as e:
            print(e)
            self.message_critical("Произошла ошибка, попробуйте еще раз!")
            logging.error(f"Ошибка {e}")
        

    # Tab 4
    def func_page7_tab4_btn_refresh(self):
        try:
            self.list_tickets = db.get_ticket()
            summ_tickets = 0

            self.page7_tab4_table_tickets.setRowCount(0)
            for i in self.list_tickets:
                summ_tickets += int(i[9])
                row = self.page7_tab4_table_tickets.rowCount()
                self.page7_tab4_table_tickets.setRowCount(row + 1)
                self.page7_tab4_table_tickets.setItem(row, 0, QTableWidgetItem(str(i[1]) + " " + str(i[2])))
                self.page7_tab4_table_tickets.setItem(row, 1, QTableWidgetItem(str(i[3]) + " " + str(i[4])))
                self.page7_tab4_table_tickets.setItem(row, 2, QTableWidgetItem(str(i[5]) + " " + str(i[6])))
                self.page7_tab4_table_tickets.setItem(row, 3, QTableWidgetItem(i[7]))
                self.page7_tab4_table_tickets.setItem(row, 4, QTableWidgetItem(i[8]))
                self.page7_tab4_table_tickets.setItem(row, 5, QTableWidgetItem(str(i[10])))
                self.page7_tab4_table_tickets.setItem(row, 6, QTableWidgetItem('Активный' if i[11] else 'Не активный'))
            
            self.page7_tab4_label_for_sum_price_tickets.setText(f"Сумма стоимости всех билетов: {summ_tickets}")
            logging.info("Страница с билетами успешно загружена")
        except Exception as e:
            print(e)
            logging.error(f"Ошибка: {e}")

    def func_page7_tab4_select_ticket(self):
        selected_items = self.page7_tab4_table_tickets.selectedItems()
        if selected_items:
            item = selected_items[0]
            row = item.row()
            data = self.page7_tab4_table_tickets.item(row, 0)
            tr = self.page7_tab4_table_tickets.item(row, 1)
            data = (data.text()).split()
            self.page7_tab4_label_for_fio.setText(f"Выбран билет: {data[1]} {data[0]} Поезд: {tr.text()}")
            for i in self.list_tickets:
                if data[0] == i[1] and data[1] == i[2]:
                    self.page7_tab4_current_ticket = i[0]
            logging.info("Билет успешно выбран")
            
    def func_page7_tab4_delete_ticket(self):
        if self.message_question("Вы уверены, что хотите удалить билет?"):
            db.delete_ticket(self.page7_tab4_current_ticket)
            self.func_page7_tab4_btn_refresh()
            logging.info("Билет успешно удален")

    def func_page7_tab4_edit_status_ticket(self):
        stat = (int(self.page7_tab4_edit_status_ticket.currentIndex()) - 1) * -1
        db.edit_status_ticket(self.page7_tab4_current_ticket, stat)
        self.func_page7_tab4_btn_refresh()
        self.message_info("Статус билета успешно изменен!")
        logging.info("Статус билета успешно изменен")

    # Tab 5
    def func_page7_tab5_btn_refresh(self):
        ts = self.page7_tab5_sort_select.currentIndex()
        self.list_staffs = db.get_staffs(ts)

        self.page7_tab5_table_staffs.setRowCount(0)
        for i in self.list_staffs:
            row = self.page7_tab5_table_staffs.rowCount()
            self.page7_tab5_table_staffs.setRowCount(row + 1)
            self.page7_tab5_table_staffs.setItem(row, 0, QTableWidgetItem(i[1] + " " + i[2]))
            self.page7_tab5_table_staffs.setItem(row, 1, QTableWidgetItem(i[3]))
            self.page7_tab5_table_staffs.setItem(row, 2, QTableWidgetItem(i[4]))
            self.page7_tab5_table_staffs.setItem(row, 3, QTableWidgetItem(i[5]))

            if self.page7_tab5_current_staff != "":
                if self.page7_tab5_current_staff == i[0]:
                    self.page7_tab5_label_for_info.setText(f"ФИО: {i[1] + " " + i[2]} \nЛогин: {i[3]} \nДолжноть: {i[4]} \nСтанция: {i[5]} \nДата рождения: {i[6]} \nТип документа: {i[7]} \nНомер документа: {i[8]} \nНомер телефона: {i[9]} \nEmail: {i[10]}")
        
        self.page7_tab5_edit_staff_station.clear()
        self.list_stations = db.get_stations()
        for i in self.list_stations:
            self.page7_tab5_edit_staff_station.addItem(i[1])
        
        self.page7_tab5_edit_staff_position.clear()
        self.list_staff_position = db.get_staff_positions()
        for i in self.list_staff_position:
            self.page7_tab5_edit_staff_position.addItem(i[1])
        logging.info("Страница с сотрудниками успешно загружена")
        
    def func_page7_tab5_select_sort(self):
        ts = self.page7_tab5_sort_select.currentIndex()
        if ts == 0:
            self.page7_tab5_label_verification.setVisible(True)
            self.page7_tab5_btn_verification.setVisible(True)
            self.func_page7_tab5_btn_refresh()
        else:
            self.page7_tab5_label_verification.setVisible(False)
            self.page7_tab5_btn_verification.setVisible(False)
            self.func_page7_tab5_btn_refresh()

    def func_page7_tab5_select_staff(self):
        selected_items = self.page7_tab5_table_staffs.selectedItems()
        if selected_items:
            item = selected_items[0]
            row = item.row()
            data = self.page7_tab5_table_staffs.item(row, 0)
            login = self.page7_tab5_table_staffs.item(row, 1)
            fio = (data.text()).split()
            login = login.text()
            for i in self.list_staffs:
                if i[1] == fio[0] and i[2] == fio[1] and i[3] == login:
                    self.page7_tab5_current_staff = i[0]
                    self.func_page7_tab5_btn_refresh()
                    logging.info("Билет успешно выбран")
            

    def func_page7_tab5_edit_station(self):
        station = self.page7_tab5_edit_staff_station.currentText()
        self.list_stations = db.get_stations()
        for i in self.list_stations:
            if i[1] == station:
                station = i[0]
        db.edit_staff_station(self.page7_tab5_current_staff, station)
        self.func_page7_tab5_btn_refresh()
        self.message_info("Станнция сотрудника успешно изменена!")
        logging.info("Станция сотрудника успешно изменена")
    
    def func_page7_tab5_edit_position(self):
        pos = self.page7_tab5_edit_staff_position.currentText()
        self.list_staff_position = db.get_staff_positions()
        for i in self.list_staff_position:
            if i[1] == pos:
                pos = i[0]
        db.edit_staff_position(self.page7_tab5_current_staff, pos)
        self.func_page7_tab5_btn_refresh()
        self.message_info("Должность сотрудника успешно изменена!")
        logging.info("Должность сотрудника успешно измененна")

    def func_page7_tab5_ver_staff(self):
        if self.message_question("Вы уверены, что хотите подтвердить регистрацию сотрудника?"):
            db.ver_status_staff(self.page7_tab5_current_staff)
            self.func_page7_tab5_btn_refresh()
            self.message_info("Сотрудник успешно подтвержден!")
            logging.info("Сотрудник успешно подтвержден")

    def func_page7_tab5_add_type_document(self):
        name = self.page7_tab5_add_type_document.text()
        if name == "":
            self.message_warning("Необходимо заполнить все поля!")
            logging.error("Не заполнены все поля!")
            self.page7_tab5_add_type_document.setStyleSheet("border: 2px solid red")
        else:
            db.add_type_document(name)
            self.func_page7_tab5_btn_refresh()
            self.page7_tab5_add_type_document.setText("")
            self.page7_tab5_add_type_document.setStyleSheet("")
            self.message_info("Новый тип документа успешно добавлен!")
            logging.info("Новый тип документа успешно добавлен")

    def func_page7_tab5_add_staff_position(self):
        name = self.page7_tab5_add_staff_position.text()
        if name == "":
            self.message_warning("Необходимо заполнить все поля!")
            logging.error("Не заполнены все поля!")
            self.page7_tab5_add_staff_position.setStyleSheet("border: 2px solid red")
        else:
            db.add_staff_position(name)
            self.func_page7_tab5_btn_refresh()
            self.page7_tab5_add_staff_position.setText("")
            self.page7_tab5_add_staff_position.setStyleSheet("")
            self.message_info("Новая должность сотрудника успешно добавлена!")
            logging.info("Новая должность сотрудника успешно добавлена")

    # Tab 6
    def func_page7_tab6_bnt_refresh(self):
        self.list_users = db.get_users()

        self.page7_tab6_table_users.setRowCount(0)
        for i in self.list_users:
            row = self.page7_tab6_table_users.rowCount()
            self.page7_tab6_table_users.setRowCount(row + 1)
            self.page7_tab6_table_users.setItem(row, 0, QTableWidgetItem(i[2] + " " + i[1]))
            self.page7_tab6_table_users.setItem(row, 1, QTableWidgetItem(i[3]))
            self.page7_tab6_table_users.setItem(row, 2, QTableWidgetItem(i[4]))
            self.page7_tab6_table_users.setItem(row, 3, QTableWidgetItem(i[5]))

            if self.page7_tab6_current_user == "":
                self.page7_tab6_label_for_info.setText("Фио: \nЛогин: \nТип документа: \nНомер Документа: \nДата рождения: \nНомер телефона: \nEmail:")
            logging.info("Страница с пользователями успешно загружена")

    def func_page7_tab6_select_user(self):
        selected_items = self.page7_tab6_table_users.selectedItems()
        if selected_items:
            item = selected_items[0]
            row = item.row()
            data = self.page7_tab6_table_users.item(row, 0)
            login = self.page7_tab6_table_users.item(row, 1)
            fio = (data.text()).split()
            login = login.text()
            for i in self.list_users:
                if fio[0] == i[2] and fio[1] == i[1] and i[3] == login:
                    self.page7_tab6_current_user = i[0]
                    self.page7_tab6_label_for_info.setText(f"Фио: {i[2] + ' ' + i[1]}\nЛогин: {i[3]}\nТип документа: {i[4]}\nНомер Документа: {i[5]}\nДата рождения: {i[6]}\nНомер телефона: {i[7]}\nEmail: {i[8]}")
                    self.func_page7_tab6_bnt_refresh()
                    logging.info("Пользователь успешно выбран")
            
    def func_page7_tab6_delete_user(self):
        if self.page7_tab6_current_user != "":
            if self.message_question("Вы уверены, что хотите удалить пользователя?"):
                db.delete_user(self.page7_tab6_current_user)
                self.page7_tab6_current_user = ""
                self.func_page7_tab6_bnt_refresh()
                self.message_info("Пользователь успешно удален!")
                logging.info("Пользователь успешно удален")

    # Page 8
    # Tab 1
    def func_page8_tab1_btn_refresh(self):
        info = db.get_staff_info_for_id(self.id)
        self.page8_tab1_label_for_info.setText(f"Фио: {info[1] + " " + info[2]}\nЛогин : {info[3]}\nДолжность: {info[4]}\nСтанция работы: {info[5]}\nДата рождения: {info[6]}\nТип документа: {info[7]}\nНомер документа: {info[8]}\nНомер телефона: {info[9]}\nEmail: {info[10]}")
        logging.info("Страница профиля сотрудника успешно загружена")
        
    def func_page8_tab1_edit_fio(self):
        name = self.page8_tab1_edit_fio_name.text()
        famaly = self.page8_tab1_edit_fio_famaly.text()
        if name == "" or famaly == "":
            self.message_info("Необходимо заполнить все поля!")
            logging.error("Не заполнены все поля!")

        if name == "":
            self.page8_tab1_edit_fio_name.setStyleSheet("border: 2px solid red")
        else:
            self.page8_tab1_edit_fio_name.setStyleSheet("")

        if famaly == "":
            self.page8_tab1_edit_fio_famaly.setStyleSheet("border: 2px solid red")
        else:
            self.page8_tab1_edit_fio_famaly.setStyleSheet("")

        if name != "" and famaly != "":
            db.edit_staff_name(self.id, name, famaly)
            self.func_page8_tab1_btn_refresh()
            self.page8_tab1_edit_fio_name.setText("")
            self.page8_tab1_edit_fio_famaly.setText("")
            self.message_info("Ваши фамилия и имя успешно изменены!")
            logging.info("Имя и фамилия сотруднка успешно изменены")

    def func_page8_tab1_edit_birthdate(self):
        date = self.page8_tab1_edit_birthdate.text()
        date = date[6:10]+date[3:5]+date[0:2]
        db.edit_staff_birthdate(self.id, date)
        self.func_page8_tab1_btn_refresh()
        self.message_info("Ваша дата рождения успешно изменена!")
        logging.info("Дата рождения сотрудника успешно изменена")

    def func_page8_tab1_edit_number_phone(self):
        number = self.page8_tab1_edit_number_phone.text()
        if number == "":
            self.message_warning("Необходимо заполнить все поля!")
            logging.error("Не заполнены все поля!")
            self.page8_tab1_edit_number_phone.setStyleSheet("border: red 2px solid")
        else:
            db.edit_staff_number_phone(self.id, number)
            self.func_page8_tab1_btn_refresh()
            self.page8_tab1_edit_number_phone.setStyleSheet("")
            self.page8_tab1_edit_number_phone.setText("")
            logging.info("Номер телефона успешно изменен")

    def func_page8_tab1_edit_email(self):
        email = self.page8_tab1_edit_email.text()
        if email == "":
            self.message_warning("Необходимо заполнить все поля!")
            logging.error("Не заполнены все поля!")
            self.page8_tab1_edit_email.setStyleSheet("border: 2px solid red")
        elif '@' not in email:
            self.message_warning("Ваш Email должен содержать знак '@'!")
            logging.error("Email должен содержать знак '@'")
            self.page8_tab1_edit_email.setStyleSheet("border: 2px solid red")
        else:
            db.edit_staff_email(self.id, email)
            self.func_page8_tab1_btn_refresh()
            self.page8_tab1_edit_email.setStyleSheet("")
            self.page8_tab1_edit_email.setText("")
            self.message_info("Ваш Email успешно изменен!")
            logging.info("Email сотрудника успешно изменен")
            

    # Tab 2
    def func_page8_tab2_btn_refresh(self):
        self.list_trains = db.get_trains()
        self.page8_tab2_table_trains.setRowCount(0)

        for i in self.list_trains:
            row = self.page8_tab2_table_trains.rowCount()
            self.page8_tab2_table_trains.setRowCount(row + 1)
            self.page8_tab2_table_trains.setItem(row, 0, QTableWidgetItem(i[1]))
            self.page8_tab2_table_trains.setItem(row, 1, QTableWidgetItem(i[2]))
            self.page8_tab2_table_trains.setItem(row, 2, QTableWidgetItem(i[3]))
            self.page8_tab2_table_trains.setItem(row, 3, QTableWidgetItem(str(i[4])))
            self.page8_tab2_table_trains.setItem(row, 4, QTableWidgetItem(i[5]))
            self.page8_tab2_table_trains.setItem(row, 5, QTableWidgetItem('Активный' if i[6] == 1 else 'Не активный'))
            if self.page8_tab2_table_trains.item(row, 5).text() == 'Активный':
                self.page8_tab2_table_trains.item(row, 5).setBackground(QColor(0, 255, 0))
            else:
                self.page8_tab2_table_trains.item(row, 5).setBackground(QColor(255, 0, 0))

        self.page8_tab2_table_trains.setColumnHidden(0, not self.page8_tab2_select_number_train.isChecked())
        self.page8_tab2_table_trains.setColumnHidden(1, not self.page8_tab2_select_name_train.isChecked())
        self.page8_tab2_table_trains.setColumnHidden(2, not self.page8_tab2_select_type_train.isChecked())
        self.page8_tab2_table_trains.setColumnHidden(3, not self.page8_tab2_select_count_wagons_train.isChecked())
        self.page8_tab2_table_trains.setColumnHidden(4, not self.page8_tab2_select_route_train.isChecked())
        self.page8_tab2_table_trains.setColumnHidden(5, not self.page8_tab2_select_status_train.isChecked())
        logging.info("Страница с поездами успешно загружена")

    # Tab 3
    def func_page8_tab3_btn_refresh(self):
        self.list_stations = db.get_stations()

        self.page8_tab3_table_stations.setRowCount(0)
        for i in self.list_stations:
                row = self.page8_tab3_table_stations.rowCount()
                self.page8_tab3_table_stations.setRowCount(row + 1)
                self.page8_tab3_table_stations.setItem(row, 0, QTableWidgetItem(i[1]))
                self.page8_tab3_table_stations.setItem(row, 1, QTableWidgetItem(i[2]))
                self.page8_tab3_table_stations.setItem(row, 2, QTableWidgetItem(i[3]))
                self.page8_tab3_table_stations.setItem(row, 3, QTableWidgetItem(i[4]))
                self.page8_tab3_table_stations.setItem(row, 4, QTableWidgetItem('Активный' if i[5] == 1 else 'Не активный'))
        logging.info("Страница со станциями успешно загружена")

    # Page 9
    # Tab 1
    def func_page9_tab1_btn_refresh(self):
        i = db.get_info_user_for_id(self.id)
        self.p_id = i[0]
        self.page9_tab1_label_for_fio.setText(f"Фио: {i[1] + " " + i[2]}\nЛогин: {i[3]}\nТип документа: {i[4]}\nНомер Документа: {i[5]}\nДата рождения: {i[6]}\nНомер телефона: {i[7]}\nEmail: {i[8]}")
        self.page9_tab1_edit_type_document_select.clear()
        self.page9_tab1_edit_email.setText("")
        self.page9_tab1_edit_fio_famalt.setText("")
        self.page9_tab1_edit_fio_name.setText("")
        self.page9_tab1_edit_number_phone.setText("")
        self.page9_tab1_edit_type_document_number.setText("")
        self.list_type_document = db.get_types_document()
        for i in self.list_type_document:
            self.page9_tab1_edit_type_document_select.addItem(i[1])
        logging.info("Страница личного профиля пользователя успешно загружена")

    def func_page9_tab1_edit_fio(self):
        name = self.page9_tab1_edit_fio_name.text()
        famaly = self.page9_tab1_edit_fio_famalt.text()
        if name == "" or famaly == "":
            self.message_warning("Необходимо заполнить все поля!")
            logging.error("Необходимо заполнить все поля")
        if name == "":
            self.page9_tab1_edit_fio_name.setStyleSheet("border: 2px solid red")
        else:
            self.page9_tab1_edit_fio_name.setStyleSheet("")
        
        if famaly == "":
            self.page9_tab1_edit_fio_famalt.setStyleSheet("border: 2px solid red")
        else:
            self.page9_tab1_edit_fio_famalt.setStyleSheet("")

        if name != "" and famaly != "":
            db.edit_user_fio(self.id, name, famaly)
            self.func_page9_tab1_btn_refresh()
            self.page9_tab1_edit_fio_name.setText("")
            self.page9_tab1_edit_fio_famalt.setText("")
            self.message_info("Ваши фамилия и имя успешно изменены!")
            logging.info("Имя и фамилия пользователя успешно изменены")

    def func_page9_tab1_edit_birthdate(self):
        date = self.page9_tab1_edit_birthdate.text()
        date = date[6:10]+date[3:5]+date[0:2]
        db.edit_user_birthdate(self.id, date)
        self.func_page9_tab1_btn_refresh()
        self.message_info("Ваша дата рождения успешно изменена!")
        logging.info("Дата рождения сотрудника успешно изменена")

    def func_page9_tab1_edit_number_phone(self):
        number = self.page9_tab1_edit_number_phone.text()
        if number == "":
            self.message_warning("Необходимо заполнить все поля!")
            logging.error("Необходимо заполнить все поля")
            self.page9_tab1_edit_number_phone.setStyleSheet("border: 2px solid red")
        else:
            db.edit_user_number_phone(self.id, number)
            self.func_page9_tab1_btn_refresh()
            self.page9_tab1_edit_number_phone.setStyleSheet("")
            self.page9_tab1_edit_number_phone.setText("")
            self.message_info("Ваш номер телефона успешно изменен!")
            logging.info("Номер телефона пользователя успешно изменен")

    def func_page9_tab1_edit_email(self):
        email = self.page9_tab1_edit_email.text()
        if email == "":
            self.message_warning("Необходимо заполнить все поля!")
            logging.error("Необходимо заполнить все поля")
            self.page9_tab1_edit_email.setStyleSheet("border: 2px solid red")
        elif '@' not in email:
            self.message_warning("Ваш Email должен содержать знак '@'!")
            logging.error("Email должен содержать знак '@'")
            self.page9_tab1_edit_email.setStyleSheet("border: 2px solid red")
        else:
            db.edit_user_email(self.id, email)
            self.func_page9_tab1_btn_refresh()
            self.page9_tab1_edit_email.setStyleSheet("")
            self.page9_tab1_edit_email.setText("")
            self.message_info("Ваш Email успешно изменен!")
            logging.info("Email пользователя успешно изменен")

    def func_page9_tab1_edit_type_document(self):
        type = self.page9_tab1_edit_type_document_select.currentText()
        self.list_type_document = db.get_types_document()
        for i in self.list_type_document:
            if i[1] == type:
                type = i[0]
        number = self.page9_tab1_edit_type_document_number.text()
        if number == "":
            self.message_warning("Необходимо заполнить все поля!")
            logging.error("Необходимо заполнить все поля")
            self.page9_tab1_edit_type_document_number.setStyleSheet("border: 2px solid red")
        else:
            db.edit_user_type_document(self.id, type, number)
            self.func_page9_tab1_btn_refresh()
            self.page9_tab1_edit_type_document_number.setStyleSheet("")
            self.page9_tab1_edit_type_document_number.setText("")
            self.message_info("Ваш документ успешно изменен!")
            logging.info("Документ пользователя успешно изменен")

    # Tab 2
    def func_page9_tab2_btn_refresh(self):
        self.list_routes = db.get_routes_for_user_copy(0, 0, 0)
        self.page9_tab2_table_routes.setRowCount(0)

        for i in self.list_routes:
            row = self.page9_tab2_table_routes.rowCount()
            self.page9_tab2_table_routes.setRowCount(row + 1)
            self.page9_tab2_table_routes.setItem(row, 0, QTableWidgetItem(i[1]))
            self.page9_tab2_table_routes.setItem(row, 1, QTableWidgetItem(i[2]))
            self.page9_tab2_table_routes.setItem(row, 2, QTableWidgetItem(i[3]))
            self.page9_tab2_table_routes.setItem(row, 3, QTableWidgetItem(i[5] + " " + i[6]))
            self.page9_tab2_table_routes.setColumnWidth(4, 80)
            self.page9_tab2_table_routes.setRowHeight(4, 40)
            label = QLabel()
            if str(i[8]) == "None":
                pixmap = QPixmap(r"UI\type_train_imgs\default_img.png")
            else:
                pixmap = QPixmap(str(i[8]))
            label.setPixmap(pixmap.scaled(30, 30, Qt.KeepAspectRatio))
            label.setAlignment(Qt.AlignCenter)
            self.page9_tab2_table_routes.setCellWidget(row, 4, label)
            self.page9_tab2_table_routes.setItem(row, 5, QTableWidgetItem(i[7]))

        self.list_stations = db.get_stations()
        self.page9_tab2_select_sort_start.clear()
        self.page9_tab2_select_sort_end.clear()
        self.page9_tab2_select_sort_type_train.clear()
        self.page9_tab2_select_sort_start.addItem("Не указано")
        self.page9_tab2_select_sort_end.addItem("Не указано")
        self.page9_tab2_select_sort_type_train.addItem("Не указано")
        for i in self.list_stations:
            self.page9_tab2_select_sort_start.addItem(i[1])
            self.page9_tab2_select_sort_end.addItem(i[1])
        self.list_type_train = db.get_types_train()
        for i in self.list_type_train:
            self.page9_tab2_select_sort_type_train.addItem(i[1])
        logging.info("Страница маршрутов успешно загружена")

    def func_page9_tab2_select_st(self):
        start = self.page9_tab2_select_sort_start.currentText()
        end = self.page9_tab2_select_sort_end.currentText()
        type = self.page9_tab2_select_sort_type_train.currentText()
        self.list_stations = db.get_stations()

        for i in self.list_stations:
            if i[1] == start:
                start = i[0]
                break
        else:
            start = 0
        for i in self.list_stations:
            if i[1] == end:
                end = i[0]
                break
        else:
            end = 0
        for i in self.list_type_train:
            if i[1] == type:
                type = i[0]
                break
        else:
            type = 0

        self.list_routes = db.get_routes_for_user_copy(start, end, type)
        self.page9_tab2_table_routes.setRowCount(0)
        for i in self.list_routes:
            row = self.page9_tab2_table_routes.rowCount()
            self.page9_tab2_table_routes.setRowCount(row + 1)
            self.page9_tab2_table_routes.setItem(row, 0, QTableWidgetItem(i[1]))
            self.page9_tab2_table_routes.setItem(row, 1, QTableWidgetItem(i[2]))
            self.page9_tab2_table_routes.setItem(row, 2, QTableWidgetItem(i[3]))
            self.page9_tab2_table_routes.setItem(row, 3, QTableWidgetItem(i[5] + " " + i[6]))
            self.page9_tab2_table_routes.setColumnWidth(4, 80)
            self.page9_tab2_table_routes.setRowHeight(4, 40)
            label = QLabel()
            if str(i[8]) == "None":
                pixmap = QPixmap(r"UI\type_train_imgs\default_img.png")
            else:
                pixmap = QPixmap(str(i[8]))
            label.setPixmap(pixmap.scaled(30, 30, Qt.KeepAspectRatio))
            label.setAlignment(Qt.AlignCenter)
            self.page9_tab2_table_routes.setCellWidget(row, 4, label)
            self.page9_tab2_table_routes.setItem(row, 5, QTableWidgetItem(i[7]))
            logging.info("Остановка успешно выбрана")


    # Tab 3
    def func_page9_tab3_refresh(self):
        self.list_routes = db.get_routes()
        self.list_trains = db.get_trains()
        self.page9_tab3_select_route.clear()
        for i in self.list_routes:
            self.page9_tab3_select_route.addItem(i[1])
        logging.info("Страница покупки билета успешно загружена")

    def func_page9_tab3_select_in_table(self):
        selected_items = self.page9_tab2_table_routes.selectedItems()
        if selected_items:
            item = selected_items[0]
            row = item.row()
            data = self.page9_tab2_table_routes.item(row, 0)
            route = data.text()
            self.page9_tab3_select_route.setCurrentText(route)
            self.page9_tab.setCurrentIndex(2)
            self.func_page9_tab3_select_route()

    def func_page9_tab3_select_route(self):
        name = self.page9_tab3_select_route.currentText()
        for i in self.list_routes:
            if i[1] == name:
                name = i[0]
                self.page9_tab3_label_station_start.setText(f"Станция отбытия: {i[2]}")
                self.page9_tab3_label_station_end.setText(f"Станция прибытия: {i[3]}")
        train = db.get_train_for_route(name)
        self.page9_tab3_label_train.setText(f"Название поезда: {train[0] + " " + train[1]}")
        self.page9_tab3_label_price.setText(f"{str(random.randrange(100, 5000))}")
        logging.info("Маршрут успешно загружен")

    def func_page9_tab3_select_place(self):
        try:
            place = self.page9_tab3_select_place.text() 
            if place == "":
                pass
            else:
                wagon = int(int(place)//50)
                self.page9_tab3_label_wagon_and_place.setText(f"Выбранный вагон и место: {wagon} вагон; {place} место")
        except:
            pass
       
    def func_page9_tab3_buy_ticket(self):
        if self.message_question("Вы уверены что хотите купить билет?"):
            id_route = self.page9_tab3_select_route.currentText()
            s1 = ""
            s2 = ""
            for i in self.list_routes:
                if i[1] == id_route:
                    id_route = i[0]
                    s1 = i[2]
                    s2 = i[3]
            self.list_stations = db.get_stations()
            for i in self.list_stations:
                if i[1] == s1:
                    s1 = i[0]
                if i[1] == s2:
                    s2 = i[0]
            name = (db.get_train_for_route(id_route))[2]
            wagon = int(int(self.page9_tab3_select_place.text())//50)
            place = int(self.page9_tab3_select_place.text())
            price = int(self.page9_tab3_label_price.text())
            us = db.get_info_user_for_id(self.id)[0]
            date = datetime.date.today()
            db.add_ticket(us, name, wagon, place, s1, s2, price, date, 1)
            self.message_info("Билет успешно куплен!")
            self.func_page9_tab4_refresh()
            logging.info("Билет успешно куплен")
        
    # Tab 4
    def func_page9_tab4_refresh(self):
        self.page9_my_tickets = db.get_ticket_by_id(self.p_id)

        self.page9_tab4_table_tickets.setRowCount(0)
        for i in self.page9_my_tickets:
            row = self.page9_tab4_table_tickets.rowCount()
            self.page9_tab4_table_tickets.setRowCount(row + 1)
            self.page9_tab4_table_tickets.setItem(row, 0, QTableWidgetItem(str(i[3]) + " " + str(i[4])))
            self.page9_tab4_table_tickets.setItem(row, 1, QTableWidgetItem(str(i[5]) + " " + str(i[6])))
            self.page9_tab4_table_tickets.setItem(row, 2, QTableWidgetItem(str(i[7])))
            self.page9_tab4_table_tickets.setItem(row, 3, QTableWidgetItem(str(i[8])))
            self.page9_tab4_table_tickets.setItem(row, 4, QTableWidgetItem(str(i[10])))
            self.page9_tab4_table_tickets.setItem(row, 5, QTableWidgetItem('Активный' if i[11] else 'Не автивный'))
            logging.info("Страница с билетами пользователя успешно загружена")

    # Other
    def open_captcha(self):
        self.captcha = captcha.DialogCaptcha()
        logging.info("Капча успешно открыта")
        self.captcha.data_sent.connect(self.handle_data)
        self.captcha.exec_()

    def handle_data(self, bool):
        if bool:
            self.func_succes_signin()
        else:
            self.message_warning("Не пройдена КАПЧА")
            logging.error("Капча не пройдена")

    def message_info(self, text):
        QMessageBox.information(self, 'Информация', text)

    def message_warning(self, text):
        QMessageBox.warning(self, 'Внимание', text)

    def message_critical(self, text):
        QMessageBox.critical(self, 'Критическое сообщение', text)

    def message_question(self, text):
        answer = QMessageBox.question(self, 'Предупреждение', text, QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        
        if answer == QMessageBox.StandardButton.Yes:
            return True
        else:
            return False

if __name__ == "__main__":
    app = QApplication([])
    window = MainWindow()
    window.show()
    app.exec_()