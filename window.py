from PySide6.QtWidgets import QMainWindow, QFrame, QHBoxLayout, QVBoxLayout, QPushButton, QStackedWidget, QLabel, QSizePolicy, QPlainTextEdit, QLineEdit, QFormLayout, QRadioButton, QGroupBox
from PySide6.QtCore import Qt
from PySide6.QtGui import QIcon, QPalette, QGuiApplication
from UI.task import taskWidget
from UI.stack import taskStack
from Backend.manager import Manager

class Window(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("ToDo Application")
        self.setMinimumSize(1220, 660)
        self.doing_stack = []
        self.completed_stack = []
        self.id = 0
        self.manager = Manager()
        self.manager.init_stack()
        self.mode = "create"
        self.editing_task = None

        self.path_back = ""
        if QGuiApplication.styleHints().colorScheme() == Qt.ColorScheme.Dark:
            self.path_back = "./Assets/arrow-dark.svg"
        else:
            self.path_back = "./Assets/arrow-light.svg" 

        if self.manager.stack:
            self.id = self.manager.stack[-1]["id"]

    def build(self):
        self.root_widget = QStackedWidget()
        self.mainpage()
        self.taskpage()
        self.root_widget.addWidget(self.root_frame)
        self.root_widget.addWidget(self.root_widget_task) # for testing purposes
        self.setCentralWidget(self.root_widget)

    def taskpage(self):
        self.root_widget_task = QFrame()
        self.root_widget_task_layout = QHBoxLayout(self.root_widget_task)
        self.root_secondary_layout = QVBoxLayout()
        self.root_secondary_layout.setAlignment(Qt.Alignment.AlignTop)

        self.menu = QFrame()
        self.menu.setAutoFillBackground(True)
        pam = self.menu.palette()
        pam.setColor(QPalette.Window, pam.color(QPalette.Base).darker(110))
        self.menu.setPalette(pam)

        self.menu.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        self.menu_layout = QHBoxLayout(self.menu)
        self.menu_layout.setAlignment(Qt.AlignmentFlag.AlignLeft)
        self.menu.setMinimumHeight(50)
        self.back = QPushButton()
        self.back.setIcon(QIcon(self.path_back))
        self.back.clicked.connect(self.back_page)
        self.menu_layout.addWidget(self.back)
        
        self.taskFrame = QFrame()
        self.taskFrame.setAutoFillBackground(True)
        self.taskFrame.setMinimumWidth(720)
        self.taskFrame.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        self.taskFrame.setObjectName("tf")
        self.taskFrame_layout = QVBoxLayout(self.taskFrame)

        pal = self.taskFrame.palette()
        pal.setColor(QPalette.Window, pal.color(QPalette.Base).darker(110))
        self.taskFrame.setPalette(pal)

        left_frame = QFrame()
        left_frame.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)

        left_frame.setAutoFillBackground(True)
        mp = left_frame.palette()
        mp.setColor(QPalette.Window, mp.color(QPalette.Base).darker(110))
        left_frame.setPalette(mp)
        
        right_frame = QFrame()
        right_frame.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)

        right_frame.setAutoFillBackground(True)
        mp = left_frame.palette()
        mp.setColor(QPalette.Window, mp.color(QPalette.Base).darker(110))
        right_frame.setPalette(mp)
        
        self.task_input = QFormLayout()
        self.name = QLineEdit()
        self.name.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)

        self.priority = QGroupBox()
        self.priority_layout = QVBoxLayout()
        self.priority_l = QRadioButton("Low")
        self.priority_m = QRadioButton("Medium")
        self.priority_h = QRadioButton("High")
        self.priority_layout.addWidget(self.priority_l)
        self.priority_layout.addWidget(self.priority_m)
        self.priority_layout.addWidget(self.priority_h)
        self.priority.setLayout(self.priority_layout)

        self.priority_l.setChecked(True)

        self.description = QPlainTextEdit()
        self.description.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)        

        self.submit = QPushButton()
        self.submit.setText("Create Task")
        self.submit.clicked.connect(self.submit_button)

        self.task_input.addRow("<b>Name: </b>", self.name)
        self.task_input.addRow("<b>Priority: </b>", self.priority)
        self.task_input.addRow("<b>Description: </b>", self.description)
        self.task_input.addRow(self.submit)

        self.heading = QLabel("Create New Task")
        self.heading.setStyleSheet("font-size: 18pt; font-weight:bold")
        self.taskFrame_layout.addWidget(self.heading)
        self.taskFrame_layout.addLayout(self.task_input)

        self.root_secondary_layout.addWidget(self.menu)
        self.root_secondary_layout.addWidget(self.taskFrame)

        self.root_widget_task_layout.setContentsMargins(0, 0, 0, 0)
        self.root_widget_task_layout.setSpacing(0)
        self.root_widget_task_layout.addWidget(left_frame)
        self.root_widget_task_layout.addLayout(self.root_secondary_layout)
        self.root_widget_task_layout.addWidget(right_frame)

    def edit_page(self, task):
        if self.mode == "create":
            self.mode = "edit"

        task_map = {
            0 : self.priority_l, 1 : self.priority_m, 2 : self.priority_h
        }

        self.root_widget.setCurrentIndex(1)
        self.name.clear()
        self.description.clear()
        self.name.setText(task.name)
        task_map[task.priority].setChecked(True)
        self.description.insertPlainText(task.description)
        self.old_status = task.status
        self.heading.setText("Edit Task")
        self.submit.setText("Edit Task")
        self.editing_task = task
    
    def edit_task(self, task): 
        print("task being editted")
        priority_value = [self.priority_l.isChecked(), self.priority_m.isChecked(), self.priority_h.isChecked()]      
        priority = priority_value.index(True)
        print(task)
        task.name = self.name.text()
        task.description = self.description.toPlainText()
        task.priority = priority
        task.refresh()

        print(task.get_task().task)

        self.manager.update_task(task.id, task.get_task().task)
        print(self.manager.stack)
        self.manager.write_stack()
        self.root_widget.setCurrentIndex(0)

    def back_page(self):
        self.root_widget.setCurrentIndex(0)

    def mainpage(self):
        self.root_frame = QFrame()
        self.root_layout = QHBoxLayout(self.root_frame)

        self.mainFrame = QFrame()
        self.mainFrame_layout = QVBoxLayout()
        self.task_layout = QHBoxLayout()
        self.mainFrame.setMinimumWidth(720)

        self.mainFrame.setAutoFillBackground(True)
        mp = self.mainFrame.palette()
        mp.setColor(QPalette.Window, mp.color(QPalette.Base).darker(110))
        self.mainFrame.setPalette(mp)

        self.task_manager = QFrame()
        self.tm_layout = QHBoxLayout(self.task_manager)
        self.tm_layout.setAlignment(Qt.AlignmentFlag.AlignLeft)

        self.create_task = QPushButton("Create Task")
        self.create_task.clicked.connect(self.task_create_page)
        self.tm_layout.addWidget(self.create_task)

        self.clear_all = QPushButton("Clear All")
        self.clear_all.clicked.connect(self.clear_all_tasks)
        self.tm_layout.addWidget(self.clear_all)

        left_frame = QFrame()
        left_frame.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)

        left_frame.setAutoFillBackground(True)
        mp = left_frame.palette()
        mp.setColor(QPalette.Window, mp.color(QPalette.Base).darker(110))
        left_frame.setPalette(mp)
        
        right_frame = QFrame()
        right_frame.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)

        right_frame.setAutoFillBackground(True)
        mp = left_frame.palette()
        mp.setColor(QPalette.Window, mp.color(QPalette.Base).darker(110))
        right_frame.setPalette(mp)

        self.stack3 = taskStack([], [], self.manager, "Done")
        self.stack2 = taskStack([], self.stack3, self.manager, "Doing")
        self.stack1 = taskStack(self.stack2, self.stack3, self.manager, "To Do")

        self.stack1.tedit_signal.connect(self.edit_page)
        self.stack2.tedit_signal.connect(self.edit_page)
        self.stack3.tedit_signal.connect(self.edit_page)

        for i in self.manager.stack:
            to_add = taskWidget(i["id"], i["name"], i["description"], i["status"], i["priority"])
            if i["status"] == 0:
                self.stack1.add_task(to_add)
            elif i["status"] == 3:
                to_add.completed.setEnabled(False)
                to_add.edit_button.setEnabled(False)
                to_add.start_button.setEnabled(False)
                self.stack3.add_task(to_add)
            else:
                self.stack2.add_task(to_add)

        self.task_layout.addWidget(self.stack1)
        self.task_layout.addWidget(self.stack2)
        self.task_layout.addWidget(self.stack3)

        self.mainFrame_layout.setContentsMargins(0, 0, 0, 0)
        self.mainFrame_layout.setSpacing(0)
        self.mainFrame_layout.addWidget(self.task_manager)
        self.mainFrame_layout.addLayout(self.task_layout)

        self.root_layout.setContentsMargins(0, 0, 0, 0)
        self.root_layout.setSpacing(0)
        self.root_layout.addWidget(left_frame)
        self.mainFrame.setLayout(self.mainFrame_layout)
        self.root_layout.addWidget(self.mainFrame)
        self.root_layout.addWidget(right_frame)

    def submit_button(self):
        if self.mode == "create":
            self.task_create()
        else:
            self.edit_task(self.editing_task)

    def task_create_page(self):
        if self.mode == "edit":
            self.mode = "create"
        self.root_widget.setCurrentIndex(1)
        self.name.clear()
        self.description.clear()

        self.priority_l.setChecked(True)

    def task_create(self):
        priority_value = [self.priority_l.isChecked(), self.priority_m.isChecked(), self.priority_h.isChecked()]      

        name = self.name.text()
        description = self.description.toPlainText()
        status = 0
        priority = priority_value.index(True)

        print("new task being created")
        new_task = taskWidget(self.id, name, description, status, priority)
        self.id += 1 
        self.stack1.add_task(new_task)
        self.root_widget.setCurrentIndex(0)

        to_save = new_task.get_task()
        self.manager.add_task(to_save)
        self.manager.write_stack()

    def clear_all_tasks(self):
        self.stack1.remove_all()
        self.stack2.remove_all()
        self.stack3.remove_all()

        self.manager.stack = []
        self.manager.write_stack()
