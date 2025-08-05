import sys
import random
from PyQt6.QtWidgets import QApplication, QGridLayout, QVBoxLayout, QPushButton, QLabel, QLineEdit, QWidget, QMainWindow
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPixmap
from sqlalchemy.orm import Session


class Student:
    __dict = {}
    def __init__(self, name, national_code, password):
        self.__name = name
        self.__national_code = national_code
        self.__password = password
        self.__point = 0
        self.__rank = None
        if self not in Student.__dict:
            Student.__dict[national_code] = [name, password]
    def get_info(self):
        return {'name': self.__name, 'national_code': self.__national_code, "password": self.__password,
                 "point": self.__point, "rank": self.__rank}
    def get_dict_all_student(self):
        return Student.__dict
    

student = Student('ali mohammadi', '01923412', '123123')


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
        self.label3.setFixedHeight(16)
        self.label3.setStyleSheet('color: white; font-size: 13px;')
        self.ql1 = QLineEdit()
        self.ql2 = QLineEdit()
        self.bt1 = QPushButton("Log in")
        self.bt1.setStyleSheet('background-color: darkblue; color: white; font-size: 13px;')
        self.bt1.setFixedWidth(200)
        self.bt2 = QPushButton("Sign Up")
        self.bt2.setStyleSheet('background-color: darkblue; color: white; font-size: 13px;')
        self.bt2.setFixedWidth(200)
        self.ly0.addWidget(self.label1, 0, 0)
        self.ly0.addWidget(self.ql1, 1, 0)
        self.ly0.addWidget(self.label2, 2, 0)
        self.ly0.addWidget(self.ql2, 3, 0)
        self.ly0.addWidget(self.bt1, 4, 0)
        self.ly0.addWidget(self.bt2, 4, 1)
        self.setLayout(self.ly0)

    def _log_in_and_check_info(self):
        if self.ql1.text() == '' or self.ql2.text() == '':
            self.label3.setText("Please Complete the form")
            return 0
        national_code = self.ql1.text()
        password = self.ql2.text()
        


class StartWindow(QMainWindow):
    def __init__(self):
        super().__init__()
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
        self.new_window = MathTestWindowStart()
        self.new_window.show()


class MathTestWindowStart(QWidget):
    def __init__(self):
        super().__init__()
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
            self.question_room = QuickTestRoom(count_questions, min, max)
            self.question_room.show()
        except:
            self.label5.setText("A mistake happend, Are you sure the info that you enter in form is correct?")



class QuickTestRoom(QWidget):
    def __init__(self, count_questions, mini, maxi):
        super().__init__()
        self.count_questions = count_questions
        self.mini = mini
        self.maxi = maxi
        self.resize(600, 500)
        self.setWindowTitle("Questions")
        self.setStyleSheet("background-color: lightgreen;")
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
        self.button1.setStyleSheet('background-color: lightblue; color: black; font-size:13px;')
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
            self.label_final0 = QLabel("End of Game")
            self.label_final0.setFixedHeight(10)
            self.label_final0.setStyleSheet('color: darkblue; font-size:13px')
            self.label_final1 = QLabel(f'Your Final Score: {self.point}')
            self.label_final1.setFixedHeight(15)
            self.label_final1.setStyleSheet('color: darkblue; font-size:13px')
            self.ly0.addWidget(self.label_final0, 0, 0)
            self.ly0.addWidget(self.label_final1, 1, 0)
            




app = QApplication(sys.argv)
start_window = LogIn()
start_window.show()
app.exec()