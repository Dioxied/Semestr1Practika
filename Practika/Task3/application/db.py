import pyodbc

CONNECTION = 'DRIVER={ODBC Driver 17 for SQL Server}; SERVER=localhost; DATABASE=practika; Trusted_Connection=yes;'



def check_login(login):
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT id FROM users WHERE login=?",(login,))
            if len(cursor.fetchall()) >= 1:
                return False
            else:
                return True
    except Exception as e:
        print(e)


def authorization(login, password):
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT login, name_type_user FROM users u INNER JOIN type_user t ON u.type_user = t.id WHERE login=? AND password=?",(login, password,))
            return cursor.fetchall()
    except Exception as e:
        print(e)
        return [0]
    
def get_id_user(login, password):
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT id FROM users WHERE login=? AND password=?",(login, password))
            return cursor.fetchall()[0][0]
    except Exception as e:
        print(e)
        return [0]

def registration_user(login, password, firstname, lastname, phone_number):
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            cursor.execute("BEGIN TRANSACTION trans1")
            try:
                cursor.execute("INSERT INTO users (login, password, type_user) VALUES (?, ?, ?)",(login, password, 2,))
                cursor.execute("SELECT id FROM users WHERE login=? AND password =?",(login, password,))
                id = cursor.fetchall()[0][0]
                cursor.execute("INSERT INTO passengers (firstname, lastname, id_user, number_phone) VALUES (?, ?, ?, ?)",(firstname, lastname, id, phone_number,))
                cursor.execute("COMMIT TRANSACTION trans1")
                return True
            except Exception as e:
                print(e)
                cursor.execute("ROLLBACK TRANSACTION trans1")
                return False
    except:
        return False
    
def registration_staff(login, password, firstname, lastname, phone_number, document_number, id_type_document, id_staff_position):
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            cursor.execute("BEGIN TRANSACTION trans1")
            try:
                cursor.execute("INSERT INTO users (login, password, type_user) VALUES (?, ?, ?)",(login, password, 3))
                cursor.execute("SELECT id FROM users WHERE login=? AND password =?",(login, password,))
                id_user = cursor.fetchall()[0][0]
                cursor.execute("INSERT INTO staffs (firstname, lastname, id_user, id_staff_position, type_document, number_document, number_phone) VALUES (?, ?, ?, ?, ?, ?, ?)",(firstname, lastname, id_user, id_staff_position, id_type_document, document_number, phone_number,))
                cursor.execute("SELECT id FROM staffs WHERE id_user=?",(id_user,))
                id_staff = cursor.fetchall()[0][0]
                cursor.execute("INSERT INTO status_staff (id_staff, status) VALUES (?, ?)",(id_staff, 0,))
                cursor.execute("COMMIT TRANSACTION trans1")
                return True
            except Exception as e:
                print(e)
                cursor.execute("ROLLBACK TRANSACTION trans1")
                return False
    except:
        return False
    
def get_types_document():
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM type_document")
            return cursor.fetchall()
    except Exception as e:
        print(e)
        return []
    
def get_staff_positions():
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM staff_position")
            return cursor.fetchall()
    except Exception as e:
        print(e)
        return []
    
def get_stations():
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT s.*, (SELECT COUNT(p.id) FROM platforms p WHERE s.id = p.id_station) AS 'Count Platform'  FROM stations s LEFT JOIN platforms p ON s.id = p.id")
            return cursor.fetchall()
    except Exception as e:
        print(e)
        return []
    
def get_type_platforms():
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM type_platform")
            return cursor.fetchall()
    except Exception as e:
        print(e)
        return []
    
def delete_station(id):
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM stations WHERE id=?",(id,))
    except Exception as e:
        print(e)

def create_station(name, city, region, country):
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            cursor.execute("INSERT INTO stations (name_station, city, region, country) VALUES (?, ?, ?, ?)",(name, city, region, country,))
    except Exception as e:
        print(e)

def create_type_platform(name):
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            cursor.execute("INSERT INTO type_platform (name_type_platform) VALUES (?)",(name,))
    except Exception as e:
        print(e)

def create_platform(id_station, number, id_type, len):
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            cursor.execute("INSERT INTO platforms (id_station, number_platform, type_platform, platform_length) VALUES (?, ?, ?, ?)",(id_station, number, id_type, len,))
    except Exception as e:
        print(e)

def get_routes():
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT r.id, r.name_route, s1.name_station, s2.name_station, r.route_distance FROM routes r INNER JOIN stations s1 ON r.id_station_start_route = s1.id INNER JOIN stations s2 ON r.id_station_end_route = s2.id")
            return cursor.fetchall()
    except Exception as e:
        print(e)
        return []

def add_route(name, st_start, st_end, distance):
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            cursor.execute("INSERT INTO routes (name_route, id_station_start_route, id_station_end_route, route_distance) VALUES (?, ?, ?, ?)",(name, st_start, st_end, distance))
    except Exception as e:
        print(e)

def delete_route(id):
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM routes WHERE id=?",(id,))
    except Exception as e:
        print(e)

def get_stop_routes(id):
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT r.*, s.name_station FROM stops_route r INNER JOIN stations s ON r.id_station = s.id WHERE id_route=?",(id,))
            return cursor.fetchall()
    except Exception as e:
        print(e)
        return []

def add_stop_route(id_route, id_station, time_start, time_end):
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            cursor.execute("INSERT INTO stops_route (id_route, id_station, time_arrival, time_departure) VALUES (?, ?, ?, ?)",(id_route, id_station, time_start, time_end))
    except Exception as e:
        print(e)

def delete_stop_route(id_route, id_stop_route):
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM stops_route WHERE id_route=? AND id_station=?",(id_route, id_stop_route,))
    except Exception as e:
        print(e)

def edit_name_route(id_route, name):
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            cursor.execute("UPDATE routes SET name_route=? WHERE id=?",(name, id_route,))
    except Exception as e:
        print(e)

def get_trains(type_sort = 0):
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            if type_sort == 0: # Не Сортировать
                cursor.execute("SELECT tr.id, tr.number_train, tr.name_train, t.name_type_train, tr.number_wagons, r.name_route, tr.current_status FROM trains tr LEFT JOIN type_train t ON tr.type_train = t.id LEFT JOIN routes r ON tr.id_route = r.id")
            elif type_sort == 1: # Номер
                cursor.execute("SELECT tr.id, tr.number_train, tr.name_train, t.name_type_train, tr.number_wagons, r.name_route, tr.current_status FROM trains tr LEFT JOIN type_train t ON tr.type_train = t.id LEFT JOIN routes r ON tr.id_route = r.id ORDER BY tr.number_train")
            elif type_sort == 2: # Кол. вагонов
                cursor.execute("SELECT tr.id, tr.number_train, tr.name_train, t.name_type_train, tr.number_wagons, r.name_route, tr.current_status FROM trains tr LEFT JOIN type_train t ON tr.type_train = t.id LEFT JOIN routes r ON tr.id_route = r.id ORDER BY tr.number_wagons")
            elif type_sort == 3: # Активный
                cursor.execute("SELECT tr.id, tr.number_train, tr.name_train, t.name_type_train, tr.number_wagons, r.name_route, tr.current_status FROM trains tr LEFT JOIN type_train t ON tr.type_train = t.id LEFT JOIN routes r ON tr.id_route = r.id WHERE tr.current_status = 1")
            elif type_sort == 4: # Не активный
                cursor.execute("SELECT tr.id, tr.number_train, tr.name_train, t.name_type_train, tr.number_wagons, r.name_route, tr.current_status FROM trains tr LEFT JOIN type_train t ON tr.type_train = t.id LEFT JOIN routes r ON tr.id_route = r.id WHERE tr.current_status = 0")
            return cursor.fetchall()
    except Exception as e:
        print(e)
        return []

def get_types_train():
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM type_train")
            return cursor.fetchall()
    except Exception as e:
        print(e)
        return []
    
def add_new_train(number_train, name, type, number_wagons, id_route):
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            cursor.execute("INSERT INTO trains (number_train, name_train, type_train, number_wagons, id_route) VALUES (?, ?, ?, ?, ?)",(number_train, name, type, number_wagons, id_route,))
    except Exception as e:
        print(e)
    
def add_new_type_train(name):
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            cursor.execute("INSERT INTO type_train (name_type_train) VALUES (?)",(name,))
    except Exception as e:
        print(e)

def add_new_type_train_with_img(name, url):
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            cursor.execute("INSERT INTO type_train (name_type_train, url_img) VALUES (?, ?)",(name, url,))
    except Exception as e:
        print(e)
    
def delete_train(id):
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM trains WHERE id=?",(id,))
    except Exception as e:
        print(e)

def edit_status_train(id, stat):
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            cursor.execute("UPDATE trains SET current_status=? WHERE id=?",(stat, id,))
    except Exception as e:
        print(e)

def edit_name_train(id, name):
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            cursor.execute("UPDATE trains SET name_train=? WHERE id=?",(name, id,))
    except Exception as e:
        print(e)
    
def edit_number_wagons_train(id, count):
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            cursor.execute("UPDATE trains SET number_wagons=? WHERE id=?",(count, id,))
    except Exception as e:
        print(e)

def edit_train_route(id, route):
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            cursor.execute("UPDATE trains SET id_route=? WHERE id=?",(route, id,))
    except Exception as e:
        print(e)

def get_ticket():
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT t.id, p.firstname, p.lastname, tr.number_train, tr.name_train, t.number_waagon, t.number_place, s1.name_station, s2.name_station, t.price, t.date_purchase, t.status FROM tickets t LEFT JOIN passengers p ON t.id_passenger = p.id LEFT JOIN trains tr ON t.id_train = tr.id LEFT JOIN stations s1 ON t.id_station_arrival = s1.id LEFT JOIN stations s2 ON t.id_station_departure = s2.id")
            return cursor.fetchall()
    except Exception as e:
        print(e)
        return []
    
def get_ticket_by_id(id):
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT t.id, p.firstname, p.lastname, tr.number_train, tr.name_train, t.number_waagon, t.number_place, s1.name_station, s2.name_station, t.price, t.date_purchase, t.status FROM tickets t LEFT JOIN passengers p ON t.id_passenger = p.id LEFT JOIN trains tr ON t.id_train = tr.id LEFT JOIN stations s1 ON t.id_station_arrival = s1.id LEFT JOIN stations s2 ON t.id_station_departure = s2.id WHERE t.id_passenger=?",(id,))
            return cursor.fetchall()
    except Exception as e:
        print(e)
        return []

def delete_ticket(id):
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM tickets WHERE id=?",(id,))
    except Exception as e:
        print(e)

def edit_status_ticket(id, stat):
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            cursor.execute("UPDATE tickets SET status=? WHERE id=?",(stat, id))
    except Exception as e:
        print(e)

def get_staffs(ts):
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            if ts == 0:
                cursor.execute("SELECT st.id, st.firstname, st.lastname, us.login, staff_position.name_position, s.name_station, st.birhtdate, td.name_type_document, st.number_document, st.number_phone, st.email, status_staff.status FROM staffs st LEFT JOIN users us ON st.id_user = us.id LEFT JOIN stations s ON st.id_station = s.id LEFT JOIN staff_position ON st.id_staff_position = staff_position.id LEFT JOIN type_document td ON st.type_document = td.id LEFT JOIN status_staff ON st.id = status_staff.id_staff WHERE status_staff.status=?",(ts,))
            elif ts == 1:
                cursor.execute("SELECT st.id, st.firstname, st.lastname, us.login, staff_position.name_position, s.name_station, st.birhtdate, td.name_type_document, st.number_document, st.number_phone, st.email, status_staff.status FROM staffs st LEFT JOIN users us ON st.id_user = us.id LEFT JOIN stations s ON st.id_station = s.id LEFT JOIN staff_position ON st.id_staff_position = staff_position.id LEFT JOIN type_document td ON st.type_document = td.id LEFT JOIN status_staff ON st.id = status_staff.id_staff WHERE status_staff.status=?",(ts,))
            return cursor.fetchall()
    except Exception as e:
        print(e)
        return []

def get_staff_positions():
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM staff_position")
            return cursor.fetchall()
    except Exception as e:
        print(e)
        return []
    
def edit_staff_station(id, st):
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            cursor.execute("UPDATE staffs SET id_station=? WHERE id=?",(st, id,))
    except Exception as e:
        print(e)
    
def edit_staff_position(id, pos):
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            cursor.execute("UPDATE staffs SET id_staff_position=? WHERE id=?",(pos, id,))
    except Exception as e:
        print(e)

def ver_status_staff(id):
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            cursor.execute("UPDATE status_staff SET status=1 WHERE id=?",(id,))
    except Exception as e:
        print(e)
    
def add_type_document(name):
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            cursor.execute("INSERT INTO type_document (name_type_document) VALUES (?)",(name,))
    except Exception as e:
        print(e)
    
def add_staff_position(name):
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            cursor.execute("INSERT INTO staff_position (name_position) VALUES (?)",(name,))
    except Exception as e:
        print(e)

def get_users():
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT p.id, p.firstname, p.lastname, u.login, tp.name_type_document, p.number_document, p.birhtdate, p.number_phone, p.email FROM passengers p LEFT JOIN users u ON p.id_user = u.id LEFT JOIN type_document tp ON p.type_document = tp.id")
            return cursor.fetchall()
    except Exception as e:
        print(e)
        return []

def delete_user(id):
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT id_user FROM passengers WHERE id=?",(id,))
            id_user = cursor.fetchall()[0][0]
            cursor.execute("DELETE FROM users WHERE id=?",(id_user,))
    except Exception as e:
        print(e)
def get_ver_staff(login, password):
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT id FROM users WHERE login=? AND password=?",(login, password))
            id_user = cursor.fetchall()[0][0]
            cursor.execute("SELECT st.status FROM staffs INNER JOIN status_staff st ON st.id_staff = staffs.id WHERE staffs.id_user=?",(id_user,))
            return cursor.fetchall()[0][0]
    except Exception as e:
        print(e)
        return []
    
def get_staff_info_for_id(id):
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT st.id, st.firstname, st.lastname, us.login, staff_position.name_position, s.name_station, st.birhtdate, td.name_type_document, st.number_document, st.number_phone, st.email, status_staff.status FROM staffs st LEFT JOIN users us ON st.id_user = us.id LEFT JOIN stations s ON st.id_station = s.id LEFT JOIN staff_position ON st.id_staff_position = staff_position.id LEFT JOIN type_document td ON st.type_document = td.id LEFT JOIN status_staff ON st.id = status_staff.id_staff WHERE st.id_user=?",(id,))
            return cursor.fetchall()[0]
    except Exception as e:
        print(e)
        return []

def edit_staff_name(id, name, famaly):
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            cursor.execute("UPDATE staffs SET firstname=? WHERE id_user=?",(name, id))
            cursor.execute("UPDATE staffs SET lastname=? WHERE id_user=?",(famaly, id))
    except Exception as e:
        print(e)

def edit_staff_birthdate(id, date):
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            cursor.execute("UPDATE staffs SET birhtdate=? WHERE id_user=?",(date, id))
    except Exception as e:
        print(e)
        return []

def edit_staff_number_phone(id, number):
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            cursor.execute("UPDATE staffs SET number_phone=? WHERE id_user=?",(number, id))
    except Exception as e:
        print(e)

def edit_staff_email(id, email):
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            cursor.execute("UPDATE staffs SET email=? WHERE id_user=?",(email, id))
    except Exception as e:
        print(e)

def get_info_user_for_id(id):
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT p.id, p.firstname, p.lastname, u.login, tp.name_type_document, p.number_document, p.birhtdate, p.number_phone, p.email FROM passengers p LEFT JOIN users u ON p.id_user = u.id LEFT JOIN type_document tp ON p.type_document = tp.id WHERE p.id_user=?",(id,))
            return cursor.fetchall()[0]
    except Exception as e:
        print(e)
        return []
    
def edit_user_fio(id, name, famaly):
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            cursor.execute("UPDATE passengers SET firstname=?, lastname=? WHERE id_user=?",(name, famaly, id,))
    except Exception as e:
        print(e)
    
def edit_user_birthdate(id, date):
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            cursor.execute("UPDATE passengers SET birhtdate=? WHERE id_user=?",(date, id,))
    except Exception as e:
        print(e)

def edit_user_number_phone(id, number):
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            cursor.execute("UPDATE passengers SET number_phone=? WHERE id_user=?",(number, id,))
    except Exception as e:
        print(e)

def edit_user_email(id, email):
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            cursor.execute("UPDATE passengers SET email=? WHERE id_user=?",(email, id,))
    except Exception as e:
        print(e)
    
def edit_user_type_document(id, id_type, number):
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            cursor.execute("UPDATE passengers SET type_document=? WHERE id_user=?",(id_type, id,))
            cursor.execute("UPDATE passengers SET number_document=? WHERE id_user=?",(number, id,))
    except Exception as e:
        print(e)

def get_routes_for_user(start=0, end=0, type = 0):
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            if start != 0 and end == 0:
                cursor.execute("SELECT r.id, r.name_route, s.name_station, s2.name_station, t.id, t.number_train, t.name_train, type_train.name_type_train FROM trains t INNER JOIN routes r ON t.id_route = r.id INNER JOIN stations s ON r.id_station_start_route = s.id INNER JOIN stations s2 ON r.id_station_end_route = s2.id LEFT JOIN type_train ON t.type_train = type_train.id WHERE r.id_station_start_route=?",(start,))
            elif end != 0 and start == 0:
                cursor.execute("SELECT r.id, r.name_route, s.name_station, s2.name_station, t.id, t.number_train, t.name_train, type_train.name_type_train FROM trains t INNER JOIN routes r ON t.id_route = r.id INNER JOIN stations s ON r.id_station_start_route = s.id INNER JOIN stations s2 ON r.id_station_end_route = s2.id LEFT JOIN type_train ON t.type_train = type_train.id WHERE r.id_station_end_route=?",(end,))
            elif start != 0 and end != 0:
                cursor.execute("SELECT r.id, r.name_route, s.name_station, s2.name_station, t.id, t.number_train, t.name_train, type_train.name_type_train FROM trains t INNER JOIN routes r ON t.id_route = r.id INNER JOIN stations s ON r.id_station_start_route = s.id INNER JOIN stations s2 ON r.id_station_end_route = s2.id LEFT JOIN type_train ON t.type_train = type_train.id WHERE r.id_station_start_route=? AND r.id_station_end_route=?",(start, end,))
            elif start == 0 and end == 0:
                cursor.execute("SELECT r.id, r.name_route, s.name_station, s2.name_station, t.id, t.number_train, t.name_train, type_train.name_type_train FROM trains t INNER JOIN routes r ON t.id_route = r.id INNER JOIN stations s ON r.id_station_start_route = s.id INNER JOIN stations s2 ON r.id_station_end_route = s2.id LEFT JOIN type_train ON t.type_train = type_train.id")
            return cursor.fetchall()
    except Exception as e:
        print(e)
        return []
    
def get_routes_for_user_copy(start=0, end=0, type = 0):
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            check = False
            prompt = "SELECT r.id, r.name_route, s.name_station, s2.name_station, t.id, t.number_train, t.name_train, type_train.name_type_train, type_train.url_img FROM trains t INNER JOIN routes r ON t.id_route = r.id INNER JOIN stations s ON r.id_station_start_route = s.id INNER JOIN stations s2 ON r.id_station_end_route = s2.id LEFT JOIN type_train ON t.type_train = type_train.id"
            if start != 0 or end != 0 or type != 0:
                prompt += " WHERE "
                if start != 0:
                    adding = f"r.id_station_start_route={start}"
                    check = True
                    prompt += adding
                if end != 0:
                    adding = f"r.id_station_end_route={end}"
                    if check:
                        adding = " AND " + adding
                    check = True
                    prompt += adding
                if type != 0:
                    adding = f"t.type_train={type}"
                    if check:
                        adding = " AND " + adding
                    prompt += adding
            cursor.execute(prompt)
            return cursor.fetchall()
    except Exception as e:
        print(e)
        return []
    
def add_ticket(id_user, id_train, wagon, place, s1, s2, price, date, status=1):
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            cursor.execute("INSERT INTO tickets (id_passenger, id_train, number_waagon, number_place, id_station_departure, id_station_arrival, price, date_purchase, status) VALUES (?, ?, ?, ?, ?, ?, ?, CURRENT_TIMESTAMP, ?)",(id_user, id_train, wagon, place, s1, s2, price, status))
    except Exception as e:
        print(e)

def get_train_for_route(id):
    try:
        with pyodbc.connect(CONNECTION) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT number_train, name_train, id FROM trains WHERE id_route=?",(id,))
            return cursor.fetchall()[0]
    except Exception as e:
        print(e)
