from PySide6.QtWidgets import QWidget, QVBoxLayout, QFrame, QScrollArea
from PySide6.QtCore import Qt

class taskStack(QWidget):
    def __init__(self):
        super().__init__()
        self.setMaximumWidth(300)
        self.base = QFrame()
        self.base.setStyleSheet("#super-root {border: 1px solid black}")

        self.scroll_widget = QScrollArea()
        self.scroll_widget.setWidgetResizable(True) 

        self.root_layout = QVBoxLayout(self)
        self.base.setObjectName("super-root")
        
        self.base_layout = QVBoxLayout(self.base)
        self.base_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.scroll_widget.setWidget(self.base)

        self.root_layout.addWidget(self.scroll_widget)        
    
    def addTask(self, task):
        self.base_layout.addWidget(task)
