from PySide6.QtWidgets import QWidget, QVBoxLayout, QFrame, QScrollArea
from PySide6.QtCore import Qt, Signal
from .task import taskWidget

class taskStack(QWidget):
    tedit_signal = Signal(taskWidget)
   
    def __init__(self, doing_stack, completed_stack, manager):
        super().__init__()
        self.doing_stack = doing_stack
        self.completed_stack = completed_stack
        self.manager = manager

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
        task.tedit_signal.connect(self.edit_task_signal)
        self.base_layout.addWidget(task)
    
    def send_signal(self, id):
        sender = self.sender()
        if sender.get_task().task["status"] == 0:
            sender.status = 1
            self.manager.replace_task(id, sender)
            self.manager.write_stack() 
            self.base_layout.removeWidget(sender)
            sender.setParent(None)
            self.doing_stack.add_task(sender)

    def finished_signal(self, id):
        sender = self.sender()
        sender.status = 3
        self.base_layout.removeWidget(sender)
        sender.setParent(None)
        self.manager.replace_task(id, sender)
        self.manager.write_stack() 
        self.completed_stack.add_task(sender)
    
    def edit_task_signal(self, id):
        print("signal emitted")
        sender = self.sender()
        self.tedit_signal.emit(sender)
