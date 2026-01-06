from PySide6.QtWidgets import QWidget, QVBoxLayout, QFrame, QScrollArea
from PySide6.QtCore import Qt

class taskStack(QWidget):
    def __init__(self, doing_stack, completed_stack):
        super().__init__()
        self.doing_stack = doing_stack
        self.completed_stack = completed_stack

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
    
    def add_task(self, task):
        task.start_signal.connect(self.send_signal)
        task.check_signal.connect(self.finished_signal)
        self.base_layout.addWidget(task)
    
    def send_signal(self, status):
        sender = self.sender()
        print(status)
        if status == 0:
            sender.status = 1
            self.base_layout.removeWidget(sender)
            sender.setParent(None)
            self.doing_stack.add_task(sender)

    def finished_signal(self, status):
        sender = self.sender()
        self.base_layout.removeWidget(sender)
        sender.setParent(None)
        self.completed_stack.add_task(sender)

