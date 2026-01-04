from PySide6.QtWidgets import QApplication, QMainWindow, QFrame, QHBoxLayout, QVBoxLayout, QPushButton
from UI.task import taskWidget
from UI.stack import taskStack
import sys

class Window(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("ToDo Application")
        self.setMinimumSize(1220, 660)

    def build(self):
        self.mainFrame = QFrame()
        self.mainFrame_layout = QVBoxLayout()
        self.task_layout = QHBoxLayout()

        self.stack1 = taskStack()
        self.stack2 = taskStack()
        self.stack3 = taskStack()

        self.task1 = taskWidget(0, "Something", "Something else", 0, 0)

        for i in range(30):
            self.stack1.addTask(taskWidget(i, f"Task {i}", "Description", 0, 0))

        self.task_layout.addWidget(self.stack1)
        self.task_layout.addWidget(self.stack2)
        self.task_layout.addWidget(self.stack3)
        self.mainFrame_layout.addLayout(self.task_layout)

        self.mainFrame.setLayout(self.mainFrame_layout)

        self.setCentralWidget(self.mainFrame)

app = QApplication(sys.argv)
window  = Window()
window.build()
window.show()
app.exec()