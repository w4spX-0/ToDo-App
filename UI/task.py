from PySide6.QtWidgets import QWidget, QHBoxLayout, QVBoxLayout, QPushButton, QLabel, QCheckBox, QFrame
from PySide6.QtCore import Qt
from PySide6.QtGui import QIcon
from Backend.task import Task

class taskWidget(QWidget):
    def __init__(self, id, name, description, status = 0, priority= 0):
        super().__init__()
        self.status_map = {
            0 : "Not Started",
            1 : "Doing",
            2 : "Paused",
            3 : "Completed"
        }

        self.priority_map = {
            0 : "None",
            1 : "Low",
            2 : "Medium",
            3 : "High"
        }
        self.id = id
        self.name = name
        self.description = description
        self.status = status
        self.priority = priority
        
        self.setMaximumSize(300, 100)
        self.body = QFrame()
        self.body.setObjectName("root")
        self.body_layout = QVBoxLayout(self.body)
        self.widget_layout = QVBoxLayout() 
        self.bottom_layout = QHBoxLayout()
        
        self.start_button = QPushButton()
        self.start_button.setIcon(QIcon("./src/Assets/play.svg"))
        self.start_button.setMaximumWidth(30)
        self.completed = QCheckBox(self.name)
        self.completed.setStyleSheet("font-size:13pt; font-weight: bold")
        self.start_button.clicked.connect(self.change_status)

        self.bottom_layout.addWidget(self.start_button)
        self.bottom_layout.setAlignment(Qt.AlignmentFlag.AlignLeft)
        self.body.setStyleSheet("#root{border: 1px solid black; border-radius:5px}")

        self.body_layout.addWidget(self.completed)
        self.body_layout.addLayout(self.bottom_layout)
        self.widget_layout.addWidget(self.body)
        self.setLayout(self.widget_layout)
    
    def getTask(self):
        task = Task(self.id, self.name, self.description, self.status, self.priority)
        return task

    def change_status(self):
        if self.status == 1:
            self.status = 2
            print("Status changed: 2")
        elif self.status == 2:
            self.status = 1
            print("Status Change: 1")
