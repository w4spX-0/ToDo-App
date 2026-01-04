from PySide6.QtWidgets import QWidget, QVBoxLayout, QFrame

class taskStack(QWidget):
    def __init__(self):
        super().__init__()
        self.setMaximumWidth(300)
        self.base = QFrame()
        self.base.setStyleSheet("#super-root {border: 1px solid black}")

        self.root_layout = QVBoxLayout(self)
        self.base.setObjectName("super-root")
        
        self.base_layout = QVBoxLayout(self.base)

        self.root_layout.addWidget(self.base)        
    
    def addTask(self, task):
        self.base_layout.addWidget(task)
