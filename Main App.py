import sys
from PyQt6.QtWidgets import QApplication, QGridLayout, QVBoxLayout, QPushButton, QLabel, QLineEdit, QWidget, QMainWindow
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPixmap
from sqlalchemy.orm import Session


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
        self.button2 = QPushButton("Academy corce")
        self.button1.setStyleSheet("color:blue; background-color:white; font-size:14px")
        self.ly0.addWidget(self.button1, 0, 0)
        self.button2.setStyleSheet("color:blue; background-color:white; font-size:14px")
        self.ly0.addWidget(self.button2, 0, 1)
        self.ly0.setAlignment(Qt.AlignmentFlag.AlignTop)

    def Open_room(self):
        pass





app = QApplication(sys.argv)
start_window = StartWindow()
start_window.show()
app.exec()