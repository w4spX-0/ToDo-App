from PySide6.QtWidgets import QWidget, QVBoxLayout, QFrame, QScrollArea, QLabel
from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QPalette
from .task import taskWidget

class taskStack(QWidget):
    tedit_signal = Signal(taskWidget)
   
    def __init__(self, doing_stack, completed_stack, manager, name):
        super().__init__()
        self.doing_stack = doing_stack
        self.completed_stack = completed_stack
        self.manager = manager
        self.name = QLabel(name)
        self.name.setStyleSheet("font-size:13pt; font-weight: bold")

        self.setMaximumWidth(300)
        self.base = QWidget()
        self.base.setAutoFillBackground(True)
        bp = self.base.palette()
        bp.setColor(QPalette.Window, bp.color(QPalette.AlternateBase))
        self.base.setPalette(bp)

        self.scroll_widget = QScrollArea()
        self.scroll_widget.setWidgetResizable(True) 

        self.root_layout = QVBoxLayout(self)
        self.root_layout.addWidget(self.name)
        self.base.setObjectName("super-root")
        
        self.base_layout = QVBoxLayout(self.base)
        self.base_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.scroll_widget.setWidget(self.base)
        self.scroll_widget.setFrameShape(QFrame.NoFrame)

        self.root_layout.addWidget(self.scroll_widget) 
        pall = self.palette()
        border_color = pall.color(QPalette.ColorRole.Dark)       
        self.setStyleSheet("#super-root{border: 1px solid "+ border_color.name()+ "; border-radius:5px}")
    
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
    
    def remove_all(self):
        while self.base_layout.count():
            item = self.base_layout.takeAt(0)
            widget = item.widget()
            widget.setParent(None)
            self.base_layout.removeWidget(widget)

