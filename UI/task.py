from PySide6.QtWidgets import QWidget, QHBoxLayout, QVBoxLayout, QPushButton, QLabel

class taskWidget(QWidget):
    def __init__(self, name, description, status = 0, priority= 0):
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

        self.setMaximumSize(300, 100)

        self.widget_layout = QVBoxLayout() 

        self.name = QLabel(name)
        self.name.setStyleSheet("font-size:13pt; font-weight: bold")

        self.priority = priority

        self.widget_layout.addWidget(self.name)

        self.setStyleSheet("background-color:black; color:white; border-radius:12px; padding:2px")
        self.setLayout(self.widget_layout)
