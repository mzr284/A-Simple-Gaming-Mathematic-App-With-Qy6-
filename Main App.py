import sys
import random
from PyQt6.QtWidgets import QApplication, QGridLayout, QVBoxLayout, QPushButton, QLabel, QLineEdit, QWidget, QMainWindow
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPixmap
from sqlalchemy.orm import Session


class Student:
    def __init__(self, name, password):
        self.name = name
        self.__password = password
        self.__point = 0
        self.__rank = None
    def get_password(self):
        return self.__password
    
student = Student('Jack Grilish', 'ALisha1385')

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
        self.button1.clicked.connect(self.start_question)
        self.ly0.addWidget(self.button1, 0, 0)
        self.setLayout(self.ly0)


    def start_question(self):
        self.question_room = QuickTestRoom()
        self.question_room.show()


class QuickTestRoom(QWidget):
    def __init__(self):
        super().__init__()
        self.resize(600, 500)
        self.setWindowTitle("Questions")
        self.setStyleSheet("background-color: lightgreen;")
        self.point = 0
        self.ly0 = QGridLayout()
        self.num1 = random.randint(10, 99)
        self.num2 = random.randint(10, 99)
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
        self.num1 = random.randint(10, 99)
        self.num2 = random.randint(10, 99)
        self.label1.setText(f'{self.num1} + {self.num2}')




app = QApplication(sys.argv)
start_window = StartWindow()
start_window.show()
app.exec()