import sys
import math
import time
import re
import random
from PyQt6.QtWidgets import QApplication, QGridLayout, QVBoxLayout, QPushButton, QLabel, QLineEdit, QWidget, QMainWindow
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QPixmap
from sqlalchemy.orm import Session

name_validator = r'^(?=.*[a-zA-Z])[a-zA-Z]+$'
password_validator = r'^(?=.*[a-zA-Z])(?=.*\d).{6,}$'
national_code_validator = r'^\d{10}$'


dict_all_data = {}

aacount_admin = 0

class Student:
    def __init__(self, name, national_code, password):
        self.__name = name
        self.__national_code = national_code
        self.__password = password
        self.__point = 0
        self.__rank = None
        if self not in dict_all_data:
            dict_all_data[self.__national_code] = self
    def get_info(self):
        return {'name': self.__name, 'national_code': self.__national_code, "password": self.__password,
                 "point": self.__point, "rank": self.__rank}
    def change_password(self, new_password):
        self.__password = new_password
    def change_point(self, points):
        self.__point += points
    def change_rank(self, rank):
        self.__rank = rank
         

student = Student('ali', '1', '2')


class LogIn(QWidget):
    def __init__(self):
        super().__init__()
        self.resize(600, 400)
        self.setWindowTitle("Log In")
        # self.picture1 = QPixmap('C:\Final_Project\entry4.png')
        # self.background = QLabel(self)
        # self.background.setPixmap(self.picture1)
        # self.background.setScaledContents(True)
        # self.background.resize(600, 400)
        self.setStyleSheet("background-color: pink")
        self.new_widget = QWidget(self)
        self.new_widget.resize(600, 400)
        self.ly0 = QGridLayout()
        self.label1 = QLabel("nationall code: ")
        self.label1.setFixedHeight(16)
        self.label1.setStyleSheet('color: white; font-size: 13px; font-weight:bold;')
        self.label2 = QLabel("password: ")
        self.label2.setFixedHeight(16)
        self.label2.setStyleSheet('color: white; font-size: 13px; font-weight:bold;')
        self.label3 = QLabel('')
        self.label3.setFixedHeight(18)
        self.label3.setStyleSheet('color: white; font-size: 14px;')
        self.ql1 = QLineEdit()
        self.ql1.setStyleSheet("background-color: white;")
        self.ql2 = QLineEdit()
        self.ql2.setStyleSheet("background-color: white;")
        self.bt1 = QPushButton("Log in")
        self.bt1.clicked.connect(self._log_in_and_check_info)
        self.bt1.setStyleSheet('background-color: white; color: blue; font-size: 13px; font-weight:bold;')
        self.bt1.setFixedWidth(200)
        self.bt2 = QPushButton("Sign Up")
        self.bt2.clicked.connect(self._sign_up)
        self.bt2.setStyleSheet('background-color: white; color: blue; font-size: 13px; font-weight:bold;')
        self.bt2.setFixedWidth(200)
        self.ly0.addWidget(self.label1, 0, 0)
        self.ly0.addWidget(self.ql1, 1, 0)
        self.ly0.addWidget(self.label2, 2, 0)
        self.ly0.addWidget(self.ql2, 3, 0)
        self.ly0.addWidget(self.bt1, 4, 0)
        self.ly0.addWidget(self.bt2, 4, 1)
        self.ly0.addWidget(self.label3, 5, 0)
        self.setLayout(self.ly0)

    def _log_in_and_check_info(self):
        if self.ql1.text() == '' or self.ql2.text() == '':
            self.label3.setText("Message: Please Complete the form")
            return 0
        national_code = self.ql1.text()
        password = self.ql2.text()
        try:
            student = dict_all_data[national_code]
            if student.get_info()['password'] == password:
                self.label3.setText("Message: Log In Successfully")
                self.main_student = student
                self.start_window = StartWindow(self.main_student)
                self.start_window.show()
            else:
                self.label3.setText("Error: Passwprd is Wrong")
        except:
            self.label3.setText("Error: Nathional Code is Wrong")

    def _sign_up(self):
        self.__sign_up_winsdow = SignUp()
        self.__sign_up_winsdow.show()
        

class SignUp(QWidget):
    def __init__(self):
        super().__init__()
        self.resize(600, 500)
        self.setWindowTitle("Sign Up")
        # self.picture = QPixmap("C:\Final_Project\log.jpg")
        # self.main_label = QLabel(self)
        # self.main_label.setPixmap(self.picture)
        # self.main_label.setScaledContents(True)
        # self.main_label.resize(600, 500)
        self.setStyleSheet("background-color: blue")
        self.ly0 = QGridLayout()
        self.label1 = QLabel("Name:")
        self.label1.setStyleSheet("color: white; font-size: 13px; font-weight: bold;")
        self.label1.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.ql1 = QLineEdit()
        self.label2 = QLabel("National Code:")
        self.label2.setStyleSheet("color: white; font-size: 13px; font-weight: bold;")
        self.label2.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.ql2 = QLineEdit()
        self.label3 = QLabel("Password: ")
        self.label3.setStyleSheet("color: white; font-size: 14px; font-weight: bold;")
        self.label3.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.ql3 = QLineEdit()
        self.label4 = QLabel("Confrim Password: ")
        self.label4.setStyleSheet("color: white; font-size: 14px; font-weight: bold;")
        self.label4.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.ql4 = QLineEdit()
        self.label5 = QLabel()
        self.label5.setStyleSheet("color: red; font-size: 14px; font-weight: bold;")
        self.label5.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        self.label5.setFixedHeight(58)
        self.bt1 = QPushButton("Sign Up")
        self.bt1.clicked.connect(self._sign_up)
        self.bt1.setStyleSheet("color: black; font-size: 13px; font-weight: bold;")
        self.ql1.setStyleSheet("background-color: white;")
        self.ql2.setStyleSheet("background-color: white;")
        self.ql3.setStyleSheet("background-color: white;")
        self.ql4.setStyleSheet("background-color: white;")
        self.bt1.setStyleSheet("background-color: white;")
        self.ly0.addWidget(self.label1, 0, 0)
        self.ly0.addWidget(self.ql1, 1, 0)
        self.ly0.addWidget(self.label2, 2, 0)
        self.ly0.addWidget(self.ql2, 3, 0)
        self.ly0.addWidget(self.label3, 4, 0)
        self.ly0.addWidget(self.ql3, 5, 0)
        self.ly0.addWidget(self.label4, 6, 0)
        self.ly0.addWidget(self.ql4, 7, 0)
        self.ly0.addWidget(self.bt1, 8, 0)
        self.ly0.addWidget(self.label4, 9, 0)
        self.ly0.addWidget(self.label5, 10, 0)
        self.setLayout(self.ly0)
    
    def _sign_up(self): 
        name = self.ql1.text()
        national_code = self.ql2.text()
        password = self.ql3.text()
        conf_pass = self.ql4.text()
        if name == "" or national_code == "" or password == "":
            self.label5.setText("Please Complete the Form")
            return 0
        if password != conf_pass:
            self.label5.setText("Error: Password not Equal with Confrim Password")
            return 0
        for key in dict_all_data:
            if national_code == key:    
                self.label5.setText("Error: This national code has signed up before")
                return 0
            if dict_all_data[key].get_info()['name'] == name:
                self.label5.setText("Error: This name has signed up before")
                return 0
        if not re.match(name_validator, name):
            self.label5.setText("Error: The name just contain letter ,1 at least.")
            return 0
        if not re.match(national_code_validator, national_code):
            self.label5.setText("Error: National code must be created with 10 numbers.")
            return 0
        if not re.match(password_validator, password):
            self.label5.setText("Error: Password must created with at least 1 number, \nat least 1 letter and 5 another characters.")
            return 0 
        new_student = Student(name, national_code, password)
        self.label5.setText("Sign Up is Successfully!\n" \
        "Welcome to this app.")
        self.label5.setStyleSheet("color: lightgreen; font-size: 15px; font-weight: bold;")
        return 1



class StartWindow(QMainWindow):
    def __init__(self, main_student):
        super().__init__()
        self.main_student = main_student
        self.resize(600, 500)
        self.setWindowTitle("new summer app!")
        # self.main_label = QLabel(self)
        # self.picture = QPixmap('C:\Final_Project\math2.jpg')
        # self.main_label.setPixmap(self.picture)
        # self.main_label.setScaledContents(True)
        # self.main_label.resize(600, 600)
        self.setStyleSheet("background-color: orange;")
        self.new_widget = QWidget(self)
        self.new_widget.resize(600, 500)
        self.ly0 = QGridLayout(self.new_widget)
        self.button1 = QPushButton('Math Room')
        self.button1.clicked.connect(self.open_room)
        self.button2 = QPushButton("Guese the number")
        self.button2.clicked.connect(self.open_geuse_room)
        self.button3 = QPushButton("Tic-Tac-Toe Game")
        self.button3.clicked.connect(self.open_tictactoe_window)
        self.button4 = QPushButton("View your Point")
        self.button4.clicked.connect(self.view_point)
        self.button1.setStyleSheet("color:blue; background-color:white; font-size:14px; font-weight:bold;")
        self.ly0.addWidget(self.button1, 0, 0)
        self.button2.setStyleSheet("color:blue; background-color:white; font-size:14px; font-weight:bold;")
        self.ly0.addWidget(self.button2, 0, 1)
        self.button3.setStyleSheet("color:blue; background-color:white; font-size:14px; font-weight:bold;")
        self.ly0.addWidget(self.button3, 1, 0)
        self.button4.setStyleSheet("color:blue; background-color:white; font-size:14px; font-weight:bold;")
        self.ly0.addWidget(self.button4, 1, 1)
        self.ly0.setAlignment(Qt.AlignmentFlag.AlignTop)

    def open_room(self):
        self.new_window = MathTestWindowStart(self.main_student)
        self.new_window.show()

    def open_geuse_room(self):
        self.new_window1 = GeuseNumber(self.main_student)
        self.new_window1.show()

    def open_tictactoe_window(self):
        self.new_window2 = TiToeTae(self.main_student)
        self.new_window2.show()

    def view_point(self):
        self.new_window3 = ViewPoint(self.main_student)
        self.new_window3.show()


class ViewPoint(QWidget):
    def __init__(self, main_student):
        super().__init__()
        self.main_student = main_student
        self.setStyleSheet("background-color: purple;")
        self.resize(250, 250)
        self.setWindowTitle("Point")
        self.ly0 = QGridLayout()
        self.label = QLabel(f"Your Point: {self.main_student.get_info()['point']}")
        self.label.setStyleSheet("color: gold; font-size: 18px; font-weight: bold;")
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.ly0.addWidget(self.label)
        self.setLayout(self.ly0)


class MathTestWindowStart(QWidget):
    def __init__(self, main_student):
        super().__init__()
        self.main_student = main_student
        self.resize(600, 500)
        self.setWindowTitle("Start")
        self.setStyleSheet("background-color: lightgreen;")
        self.ly0 = QGridLayout()
        self.button1 = QPushButton("Start")
        self.button1.setStyleSheet('background-color: white')
        self.label1 = QLabel("HEADS UP >> with each correct question you give 3 points, and with each wrong question \n you lose 1 point, " \
        "and if you don't answer nor give nor lose.\n and if you fill the A you have a free time for per questoin but at the deadline close the Test.\n" \
        "if you fill the B you have determined time for per question. you must fill A or B.")
        self.label1.setStyleSheet('color: red; font-size: 13px;')
        self.label1.setFixedSize(600, 70)
        self.label2 = QLabel('Count of Questions: ')
        self.ql1 = QLineEdit()
        self.label3 = QLabel("Minimum: ")
        self.ql2 = QLineEdit()
        self.label4 = QLabel("Maximium: ")
        self.ql3 = QLineEdit()
        self.label5 = QLabel("A > Time for Answer the whole Questions (second): ")
        self.ql4= QLineEdit()
        self.label6 = QLabel("B > Time for Answer per Question (second): ")
        self.ql5 = QLineEdit()
        self.label7 = QLabel()
        self.button1.clicked.connect(self.start_question)
        self.ly0.addWidget(self.button1, 0, 0)
        self.ly0.addWidget(self.label1, 1, 0)
        self.ly0.addWidget(self.label2, 2, 0)
        self.ly0.addWidget(self.ql1, 2, 1)
        self.ql1.setStyleSheet('background-color: white')
        self.ly0.addWidget(self.label3, 3, 0)
        self.ly0.addWidget(self.ql2, 3, 1)
        self.ql2.setStyleSheet('background-color: white')
        self.ly0.addWidget(self.label4, 4, 0)
        self.ly0.addWidget(self.ql3, 4, 1)
        self.ql3.setStyleSheet('background-color: white')
        self.ly0.addWidget(self.label5, 5, 0)
        self.ly0.addWidget(self.ql4, 5, 1)
        self.ql4.setStyleSheet('background-color: white')
        self.ly0.addWidget(self.label6, 6, 0)
        self.ly0.addWidget(self.ql5, 6, 1)
        self.ql5.setStyleSheet('background-color: white')
        self.ly0.addWidget(self.label7, 7, 0)
        self.label7.setFixedHeight(16)
        self.label7.setStyleSheet('color: red; font-size: 13px')
        self.setLayout(self.ly0)

    def start_question(self):
        if self.ql1.text() == '' or self.ql2.text() == '' or self.ql3.text() == '':
            self.label7.setText("Error: Please Complete the form")
            return 0
        if (self.ql4.text() == '' and self.ql5.text() == '') or (self.ql4.text() != '' and self.ql5.text() != ''):
            self.label7.setText("Error: Please Fill A or B.")
            return 0
        try:
            count_questions = int(self.ql1.text())
            min = int(self.ql2.text())
            max = int(self.ql3.text())
            time_A = self.ql4.text()
            time_B = self.ql5.text()
            if time_A == "":
                time = int(time_B)
                A_or_B = 'B'
            else:
                time = int(time_A)
                A_or_B = "A"
            self.question_room = QuickTestRoom(self.main_student, count_questions, min, max, time, A_or_B)
            self.question_room.show()
        except:
            self.label7.setText("A mistake happend, Are you sure the info that you enter in form is correct?")



class QuickTestRoom(QWidget):
    def __init__(self, main_student, count_questions, mini, maxi, time_A_or_B, A_or_B):
        super().__init__()
        self.main_student = main_student
        self.count_questions = count_questions
        self.mini = mini
        self.maxi = maxi
        self.time = time_A_or_B
        self.a_or_b = A_or_B
        self.resize(600, 500)
        self.setWindowTitle("Questions")
        self.setStyleSheet("background-color: lightblue;")
        self.point = 0
        self.count = 0
        self.number_of_question = 1
        self.ly0 = QGridLayout()
        self.num1 = random.randint(mini, maxi)
        self.num2 = random.randint(mini, maxi)
        self.random_num = random.randint(0, 3)
        if self.random_num == 0:
            self.math_sign = '+'
            self.answer = self.num1 + self.num2
        else:
            if self.random_num == 1:
                self.math_sign = "-"
                self.answer = self.num1 - self.num2
            else:
                if self.random_num == 2:
                    self.math_sign = "*"
                    self.answer = int(self.num1 * self.num2)
                else:
                    self.math_sign = "/"
                    self.answer = int(self.num1 // self.num2)

        self.label1 = QLabel(f'Number {self.number_of_question} >> {self.num1} {self.math_sign} {self.num2} = ?')
        self.label1.setStyleSheet('color: darkblue; font-size:15px;')
        self.ql1 = QLineEdit()
        self.ql1.setStyleSheet('background-color: white;')
        self.label2 = QLabel('Points: ')
        self.label2.setStyleSheet('color: black; font-size:13px;')
        self.ly0.addWidget(self.label1, 0, 0)
        self.ly0.addWidget(self.ql1, 1, 0)
        self.ly0.addWidget(self.label2, 3, 0)
        self.setLayout(self.ly0)
        self.timer = QTimer()
        if self.a_or_b == "A":
            self.button1 = QPushButton('submit & next')
            self.button1.setStyleSheet('background-color: white; color: black; font-size:13px;')
            self.ly0.addWidget(self.button1, 2, 0)
            QTimer.singleShot(self.time*1000, self._stop_progress)
            self.button1.clicked.connect(self.submit_next)
        if self.a_or_b == "B":
            self.timer.timeout.connect(self.submit_next)
            self.timer.start(self.time * 1000)
    
    def submit_next(self):
        self.stoped = None
        self.number_of_question += 1
        if self.ql1.text() != "":
            if self.answer == int(self.ql1.text()):
                self.point += 3
            else:
                self.point -= 1
        self.ql1.clear()
        self.label2.setText(f"Points: {self.point}")
        self.num1 = random.randint(self.mini, self.maxi)
        self.num2 = random.randint(self.mini, self.maxi)
        self.count += 1
        if self.count == self.count_questions:
            self._stop_progress()
            self.stoped = 1
            self.timer.stop()
        self.random_num = random.randint(0, 3)
        if self.random_num == 0:
            self.math_sign = '+'
            self.answer = self.num1 + self.num2
        else:
            if self.random_num == 1:
                self.math_sign = "-"
                self.answer = self.num1 - self.num2
            else:
                if self.random_num == 2:
                    self.math_sign = "*"
                    self.answer = int(self.num1 * self.num2)
                else:
                    self.math_sign = "/"
                    self.answer = int(self.num1 // self.num2)
        self.label1.setText(f'Number {self.number_of_question} >> {self.num1} {self.math_sign} {self.num2} = ?')
    
    def _stop_progress(self):
      if self.stoped != 1:
        for i in reversed(range(self.ly0.count())):
                label_for_delete = self.ly0.itemAt(i).widget()
                if label_for_delete:
                    label_for_delete.deleteLater()
        self.main_student.change_point(self.point)
        self.label_final0 = QLabel("End of Game")
        self.label_final0.setFixedHeight(10)
        self.label_final0.setStyleSheet('color: darkblue; font-size:13px')
        self.label_final1 = QLabel(f'Your Final Score: {self.point}')
        self.label_final1.setFixedHeight(15)
        self.label_final1.setStyleSheet('color: darkblue; font-size:13px')
        self.label_final2 = QLabel(f"Your point in this moment: {self.main_student.get_info()['point']}")
        self.label_final2.setFixedHeight(15)
        self.label_final2.setStyleSheet('color: darkblue; font-size:13px')
        self.ly0.addWidget(self.label_final0, 0, 0)
        self.ly0.addWidget(self.label_final1, 1, 0)
        self.ly0.addWidget(self.label_final2, 2, 0)


class GeuseNumber(QWidget):
    def __init__(self, main_student):
        super().__init__()
        self.main_student = main_student
        self.resize(600, 500)
        self.setWindowTitle("Geuse the number")
        self.setStyleSheet("background-color: lightgreen;")
        self.ly0 = QGridLayout()
        self.label1 = QLabel("From: ")
        self.ql1 = QLineEdit()
        self.ql1.setFixedWidth(120)
        self.ql1.setStyleSheet('background-color: white')
        self.label2 = QLabel("To: ")
        self.ql2 = QLineEdit()
        self.ql2.setFixedWidth(120)
        self.ql2.setStyleSheet('background-color: white')
        self.bt1 = QPushButton("start")
        self.bt1.clicked.connect(self._start_game)
        self.bt1.setStyleSheet('background-color: white')
        self.label3 = QLabel("")
        self.label3.setFixedHeight(20)
        self.label3.setStyleSheet('color: red; font-size: 13px')
        self.ly0.addWidget(self.label1, 0, 0)
        self.ly0.addWidget(self.ql1, 0, 2)
        self.ly0.addWidget(self.label2, 1, 0)
        self.ly0.addWidget(self.ql2, 1, 2)
        self.ly0.addWidget(self.bt1, 2, 1)
        self.ly0.addWidget(self.label3, 3, 1)
        self.setLayout(self.ly0)
    
    def _start_game(self):
        try:
            if self.ql1.text() == '' or self.ql2.text() == '':
                self.label3.setText("Please Complete the form")
                return 0
            self.start = int(self.ql1.text())
            self.end = int(self.ql2.text())
            self.label3.clear()
            self.new_window = GeuseNumberStart(self.main_student, self.start, self.end)
            self.new_window.show()
        except:
            self.label3.setText("A mistake happend, Are you sure the info that you enter in form is correct?")


class GeuseNumberStart(QWidget):
    def __init__(self, main_student, start, end):
        super().__init__()
        self.main_student = main_student
        self.start = start
        self.end = end
        self.count = 0
        self.point = int(math.log2(self.end - self.start + 1)) * 3
        self.target_number = random.randint(self.start, self.end)
        self.resize(600, 500)
        self.setWindowTitle("Geuse Number")
        self.setStyleSheet("background-color: lightblue;")
        self.ly0 = QGridLayout()
        self.ql1 = QLineEdit()
        self.ql1.setStyleSheet("background-color: white;")
        self.bt1 = QPushButton("start")
        self.bt1.clicked.connect(self._checked_number)
        self.bt1.setStyleSheet("background-color: white;")
        self.label1 = QLabel("")
        self.label1.setFixedHeight(20)
        self.label1.setStyleSheet("color: green; font-size: 13px; font-weight: bold;")
        self.ly0.addWidget(self.ql1, 0, 0)
        self.ly0.addWidget(self.bt1, 1, 0)
        self.ly0.addWidget(self.label1, 2, 0)
        self.setLayout(self.ly0)
    
    def _checked_number(self):
        self.count += 1
        number = int(self.ql1.text())
        if number == self.target_number:
            self._close_program()
            self.main_student.change_point(self.point)
            return 1
        if number < self.target_number:
            self.label1.setText("Go Up")
            self.point -= 3
            return 0
        self.label1.setText("Go Down")
        self.point -= 3
        return 1
    
    def _close_program(self):
        for i in reversed(range(self.ly0.count())):
            label_deleted = self.ly0.itemAt(i).widget()
            if label_deleted:
                label_deleted.deleteLater()
        self.label1 = QLabel(f"Wow : You geuse the number in {self.count} per question\nYour point in this mission: {self.point}")
        self.label1.setStyleSheet("color: green; font-size: 18px; font-weight: bold;")
        self.label1.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.ly0.addWidget(self.label1, 0, 0)
        

class TiToeTae(QWidget):
    def __init__(self, main_student):
        super().__init__()
        self.main_student = main_student
        self.setStyleSheet('background-color: lightblue;')
        self.resize(600, 600)
        self.bt_clicked = []
        self.bt_bot = []
        self.all_buttons = []
        self.ly0 = QGridLayout()
        self.bt1 = QPushButton()
        self.bt1.setStyleSheet("background: white;")
        self.bt1.setFixedSize(150, 150)
        self.bt1.clicked.connect(self._clicked)
        self.bt2 = QPushButton()
        self.bt2.setStyleSheet("background: white;")
        self.bt2.setFixedSize(150, 150)
        self.bt2.clicked.connect(self._clicked)
        self.bt3 = QPushButton()
        self.bt3.setStyleSheet("background: white;")
        self.bt3.setFixedSize(150, 150)
        self.bt3.clicked.connect(self._clicked)
        self.bt4 = QPushButton()
        self.bt4.setStyleSheet("background: white;")
        self.bt4.setFixedSize(150, 150)
        self.bt4.clicked.connect(self._clicked)
        self.bt5 = QPushButton()
        self.bt5.setStyleSheet("background: white;")
        self.bt5.setFixedSize(150, 150)
        self.bt5.clicked.connect(self._clicked)
        self.bt6 = QPushButton()
        self.bt6.setStyleSheet("background: white;")
        self.bt6.setFixedSize(150, 150)
        self.bt6.clicked.connect(self._clicked)
        self.bt7 = QPushButton()
        self.bt7.setStyleSheet("background: white;")
        self.bt7.setFixedSize(150, 150)
        self.bt7.clicked.connect(self._clicked)
        self.bt8 = QPushButton()
        self.bt8.setStyleSheet("background: white;")
        self.bt8.setFixedSize(150, 150)
        self.bt8.clicked.connect(self._clicked)
        self.bt9 = QPushButton()
        self.bt9.setStyleSheet("background: white;")
        self.bt9.setFixedSize(150, 150)
        self.bt9.clicked.connect(self._clicked)
        self.ly0.addWidget(self.bt1, 0, 0)
        self.ly0.addWidget(self.bt2, 0, 1)
        self.ly0.addWidget(self.bt3, 0, 2)
        self.ly0.addWidget(self.bt4, 1, 0)
        self.ly0.addWidget(self.bt5, 1, 1)
        self.ly0.addWidget(self.bt6, 1, 2)
        self.ly0.addWidget(self.bt7, 2, 0)
        self.ly0.addWidget(self.bt8, 2, 1)
        self.ly0.addWidget(self.bt9, 2, 2)
        self.setLayout(self.ly0)
        self.all_buttons.extend([self.bt1, self.bt2, self.bt3, self.bt4, self.bt5, self.bt6, self.bt7, self.bt8, self.bt9])

    def check_win(self, list:list):
        if self.bt1 in list and self.bt2 in list and self.bt3 in list:
            return 1
        if self.bt4 in list and self.bt5 in list and self.bt6 in list:
            return 1 
        if self.bt7 in list and self.bt8 in list and self.bt9 in list:
            return 1 
        if self.bt1 in list and self.bt4 in list and self.bt7 in list:
            return 1 
        if self.bt2 in list and self.bt5 in list and self.bt8 in list:
            return 1 
        if self.bt3 in list and self.bt6 in list and self.bt9 in list:
            return 1 
        if self.bt1 in list and self.bt5 in list and self.bt9 in list:
            return 1 
        if self.bt3 in list and self.bt5 in list and self.bt7 in list:
            return 1 
        return 0

    def _clicked(self):
        bt_clicked = self.sender()
        bt_clicked.setStyleSheet("background-color: green;")
        self.bt_clicked.append(bt_clicked)
        if self.check_win(self.bt_clicked):
            self.final("You Won !!!\nYour point: +20", "green")
            self.main_student.change_point(20)
            return 1
        self.all_buttons.remove(bt_clicked)

        if len(self.all_buttons) == 0:
            self.final("Draw", "yellow")
            return 0

        self._clicked_for_bot()

    def _clicked_for_bot(self):
        for button in self.all_buttons:
            self.bt_bot.append(button)
            if self.check_win(self.bt_bot):
                button.setStyleSheet("background-color: red;")
                self.final("You Lose  :(\nYour point: -10", "red")
                self.main_student.change_point(-10)
                return 0
            self.bt_bot.remove(button)

        for button in self.all_buttons:
            self.bt_clicked.append(button)
            if self.check_win(self.bt_clicked):
                button.setStyleSheet("background-color: red;")
                self.bt_bot.append(button)
                self.all_buttons.remove(button)
                self.bt_clicked.remove(button)
                return 0
            self.bt_clicked.remove(button)

        bt_bot1 = self.all_buttons[random.randint(0, len(self.all_buttons) - 1)]
        self.bt_bot.append(bt_bot1)
        self.all_buttons.remove(bt_bot1)
        bt_bot1.setStyleSheet("background-color: red;")

    def final(self, status, color):
        for i in reversed(range(self.ly0.count())):
                label_for_delete = self.ly0.itemAt(i).widget()
                if label_for_delete:
                    label_for_delete.deleteLater()
        label = QLabel(status)
        label.setStyleSheet(f"color: {color}; font-size: 20px; font-weight: bold")
        self.ly0.addWidget(label, 0, 0)
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
            


app = QApplication(sys.argv)
start_window = LogIn()
start_window.show()
app.exec()