import sys
import re
import random
from PyQt6.QtWidgets import QApplication, QGridLayout, QVBoxLayout, QPushButton, QLabel, QLineEdit, QWidget, QMainWindow
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPixmap
from sqlalchemy.orm import Session

name_validator = r'^(?=.*[a-zA-Z])[a-zA-Z]+$'
password_validator = r'^(?=.*[a-zA-Z])(?=.*\d).{6,}$'
national_code_validator = r'^\d{10}$'


dict_all_data = {}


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
        
    

student = Student('ali mohammadi', '1', '2')
print(student.get_info()['name'])


class LogIn(QWidget):
    def __init__(self):
        super().__init__()
        self.resize(600, 400)
        self.setWindowTitle("Log In")
        self.picture1 = QPixmap('C:\Final_Project\entry4.png')
        self.background = QLabel(self)
        self.background.setPixmap(self.picture1)
        self.background.setScaledContents(True)
        self.background.resize(600, 400)
        self.new_widget = QWidget(self)
        self.new_widget.resize(600, 400)
        self.ly0 = QGridLayout()
        self.label1 = QLabel("nationall code: ")
        self.label1.setFixedHeight(16)
        self.label1.setStyleSheet('color: white; font-size: 13px;')
        self.label2 = QLabel("password: ")
        self.label2.setFixedHeight(16)
        self.label2.setStyleSheet('color: white; font-size: 13px;')
        self.label3 = QLabel('')
        self.label3.setFixedHeight(18)
        self.label3.setStyleSheet('color: white; font-size: 14px;')
        self.ql1 = QLineEdit()
        self.ql2 = QLineEdit()
        self.bt1 = QPushButton("Log in")
        self.bt1.clicked.connect(self._log_in_and_check_info)
        self.bt1.setStyleSheet('background-color: darkblue; color: white; font-size: 13px;')
        self.bt1.setFixedWidth(200)
        self.bt2 = QPushButton("Sign Up")
        self.bt2.clicked.connect(self._sign_up)
        self.bt2.setStyleSheet('background-color: darkblue; color: white; font-size: 13px;')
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
        self.picture = QPixmap("C:\Final_Project\log.jpg")
        self.main_label = QLabel(self)
        self.main_label.setPixmap(self.picture)
        self.main_label.setScaledContents(True)
        self.main_label.resize(600, 500)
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
                self.ql4.setText("Error: This national code has signed up before")
                return 0
            if dict_all_data[key].get_info()['name'] == name:
                self.ql4.setText("Error: This name has signed up before")
                return 0
        new_student = Student(name, national_code, password)
        self.ql4.setText("Sign Up is Successfully\n" \
        "Welcome to this app")
        return 1



class StartWindow(QMainWindow):
    def __init__(self, main_student):
        super().__init__()
        self.main_student = main_student
        self.resize(600, 500)
        self.setWindowTitle("new summer app!")
        self.main_label = QLabel(self)
        self.picture = QPixmap('C:\Final_Project\math2.jpg')
        self.main_label.setPixmap(self.picture)
        self.main_label.setScaledContents(True)
        self.main_label.resize(600, 600)
        self.new_widget = QWidget(self)
        self.new_widget.resize(600, 500)
        self.ly0 = QGridLayout(self.new_widget)
        self.button1 = QPushButton('Math Room')
        self.button1.clicked.connect(self.open_room)
        self.button2 = QPushButton("Academy Corse")
        self.button1.setStyleSheet("color:blue; background-color:white; font-size:12px")
        self.ly0.addWidget(self.button1, 0, 0)
        self.button2.setStyleSheet("color:blue; background-color:white; font-size:14px")
        self.ly0.addWidget(self.button2, 0, 1)
        self.ly0.setAlignment(Qt.AlignmentFlag.AlignTop)

    def open_room(self):
        self.new_window = MathTestWindowStart(self.main_student)
        self.new_window.show()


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
        self.label1 = QLabel("HEADS UP >> with each correct question you give 3 points, and with each wrong question \nyou lose 1 point, " \
        "and if you don't answer nor give nor lose.")
        self.label1.setStyleSheet('color: red; font-size: 13px;')
        self.label1.setFixedSize(600, 50)
        self.label2 = QLabel('Count of Questions: ')
        self.ql1 = QLineEdit()
        self.label3 = QLabel("Minimum: ")
        self.ql2 = QLineEdit()
        self.label4 = QLabel("Maximium: ")
        self.ql3 = QLineEdit()
        self.label5 = QLabel()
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
        self.ly0.addWidget(self.label5, 5, 0)
        self.label5.setFixedHeight(16)
        self.label5.setStyleSheet('color: red; font-size: 13px')
        self.ql3.setStyleSheet('background-color: white')
        self.setLayout(self.ly0)

    def start_question(self):
        if self.ql1.text() == '' or self.ql2.text() == '' or self.ql3.text() == '':
            self.label5.setText("Error: Please Complete the form")
            return 0
        try:
            count_questions = int(self.ql1.text())
            min = int(self.ql2.text())
            max = int(self.ql3.text())
            self.question_room = QuickTestRoom(self.main_student, count_questions, min, max)
            self.question_room.show()
        except:
            self.label5.setText("A mistake happend, Are you sure the info that you enter in form is correct?")



class QuickTestRoom(QWidget):
    def __init__(self, main_student, count_questions, mini, maxi):
        super().__init__()
        self.main_student = main_student
        self.count_questions = count_questions
        self.mini = mini
        self.maxi = maxi
        self.resize(600, 500)
        self.setWindowTitle("Questions")
        self.setStyleSheet("background-color: lightblue;")
        self.point = 0
        self.count = 0
        self.ly0 = QGridLayout()
        self.num1 = random.randint(mini, maxi)
        self.num2 = random.randint(mini, maxi)
        self.label1 = QLabel(f'{self.num1} + {self.num2}')
        self.label1.setStyleSheet('color: darkblue; font-size:15px;')
        self.ql1 = QLineEdit()
        self.ql1.setStyleSheet('background-color: white;')
        self.button1 = QPushButton('submit & next')
        self.button1.setStyleSheet('background-color: white; color: black; font-size:13px;')
        self.label2 = QLabel('Points: ')
        self.label2.setStyleSheet('color: black; font-size:13px;')
        self.button1.clicked.connect(self.submit_next)
        self.ly0.addWidget(self.label1, 0, 0)
        self.ly0.addWidget(self.ql1, 1, 0)
        self.ly0.addWidget(self.button1, 2, 0)
        self.ly0.addWidget(self.label2, 3, 0)
        self.setLayout(self.ly0)
    
    def submit_next(self):
        answer = self.num1 + self.num2
        if self.ql1.text() != "":
            if answer == int(self.ql1.text()):
                self.point += 3
            else:
                self.point -= 1
        self.ql1.clear()
        self.label2.setText(f"Points: {self.point}")
        self.num1 = random.randint(self.mini, self.maxi)
        self.num2 = random.randint(self.mini, self.maxi)
        self.label1.setText(f'{self.num1} + {self.num2}')
        self.count += 1
        if self.count == self.count_questions:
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




app = QApplication(sys.argv)
start_window = LogIn()
start_window.show()
app.exec()