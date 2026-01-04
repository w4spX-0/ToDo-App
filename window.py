from PySide6.QtWidgets import QMainWindow, QFrame, QHBoxLayout, QVBoxLayout, QPushButton, QStackedWidget, QLabel, QPlainTextEdit
from PySide6.QtCore import Qt
from UI.task import taskWidget
from UI.stack import taskStack

class Window(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("ToDo Application")
        self.setMinimumSize(1220, 660)

    def build(self):
        self.root_widget = QStackedWidget()
        self.mainpage()
        self.taskpage()
        self.root_widget.addWidget(self.taskFrame) # for testing purposes
        self.root_widget.addWidget(self.mainFrame)
        self.setCentralWidget(self.root_widget)

    def taskpage(self):
        self.taskFrame = QFrame()
        self.taskFrame.setMaximumSize(800, 400)
        self.taskFrame_layout = QVBoxLayout(self.taskFrame)
        
        self.heading = QLabel("Create New Task")
        self.heading.setStyleSheet("font-size: 18pt; font-weight:bold")

        self.name = QLabel("Name")
        self.description = QLabel("Task Description")

        self.taskFrame_layout.addWidget(self.heading)
        self.taskFrame_layout.addWidget(self.name)
        self.taskFrame_layout.addWidget(self.description)
        

    def mainpage(self):
        self.mainFrame = QFrame()
        self.mainFrame_layout = QVBoxLayout()
        self.task_layout = QHBoxLayout()

        self.task_manager = QFrame()
        self.tm_layout = QHBoxLayout(self.task_manager)
        self.tm_layout.setAlignment(Qt.AlignmentFlag.AlignLeft)

        self.create_task = QPushButton("Create Task")
        self.tm_layout.addWidget(self.create_task)

        self.stack1 = taskStack()
        self.stack2 = taskStack()
        self.stack3 = taskStack()

        self.task1 = taskWidget(0, "Something", "Something else", 0, 0)

        for i in range(30):
            self.stack1.addTask(taskWidget(i, f"Task {i}", "Description", 0, 0))

        self.task_layout.addWidget(self.stack1)
        self.task_layout.addWidget(self.stack2)
        self.task_layout.addWidget(self.stack3)
        self.mainFrame_layout.addWidget(self.task_manager)
        self.mainFrame_layout.addLayout(self.task_layout)

        self.mainFrame.setLayout(self.mainFrame_layout)
