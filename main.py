from PySide6.QtWidgets import QApplication, QMainWindow, QFrame, QHBoxLayout, QVBoxLayout
from UI.task import taskWidget
import sys

class Window(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("ToDo Application")
        self.setMinimumSize(1220, 660)

    def build(self):
        self.mainFrame = QFrame()
        self.mainFrame_layout = QVBoxLayout()

        task1 = taskWidget(0, "Something", "Something else", 0, 1)

        self.mainFrame_layout.addWidget(task1)
        self.mainFrame.setLayout(self.mainFrame_layout)

        self.setCentralWidget(self.mainFrame)

app = QApplication(sys.argv)
window  = Window()
window.build()
window.show()
app.exec()