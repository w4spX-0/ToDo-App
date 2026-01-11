from PySide6.QtWidgets import QWidget, QHBoxLayout, QVBoxLayout, QPushButton, QLabel, QCheckBox, QFrame
from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QIcon, QPixmap, QPalette, QGuiApplication
from Backend.task import Task

class taskWidget(QWidget):
    start_signal = Signal(int)
    check_signal = Signal(int)
    tedit_signal = Signal(int)
    
    def __init__(self, id, name, description, status = 0, priority= 0):
        super().__init__()
        self.status_map = {
            0 : "Not Started",
            1 : "Doing",
            2 : "Paused",
            3 : "Completed"
        }

        self.priority_map = {
            0 : "./Assets/green.png",
            1 : "./Assets/yellow.png",
            2 : "./Assets/red.png"
        }
        self.id = id
        self.name = name
        self.l_name = name
        if len(self.name) >= 15:
            self.l_name = name[:13] + "..."

        self.path_start = ""
        self.path_edit = ""
        
        if QGuiApplication.styleHints().colorScheme() == Qt.ColorScheme.Dark:
            self.path_start = "./Assets/play-dark.svg"
            self.path_edit = "./Assets/edit-dark.svg"
        else:
            self.path_start = "./Assets/play-light.svg"
            self.path_edit = "./Assets/edit-light.svg"



        self.description = description
        self.status = status
        self.priority = priority
        self.build()
    
    def build(self):
        self.setMaximumSize(300, 100)
        self.body = QFrame()
        self.body.setObjectName("root")
        self.body.setAutoFillBackground(True)
        body_pal = self.body.palette()
        body_pal.setColor(QPalette.Window, body_pal.color(QPalette.AlternateBase).lighter(140))
        self.body.setPalette(body_pal) 

        self.body_layout = QVBoxLayout(self.body)
        self.widget_layout = QVBoxLayout() 
        self.bottom_layout = QHBoxLayout()
        
        self.start_button = QPushButton()
        self.start_button.setIcon(QIcon(self.path_start))
        self.start_button.setMaximumWidth(30)
        self.completed = QCheckBox(self.l_name)
        self.completed.setStyleSheet("font-size:13pt; font-weight: bold")
        self.priority_label = QLabel()
        img = QPixmap(self.priority_map[self.priority])
        img = img.scaled(8, 8, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation)
        self.priority_label.setPixmap(img)

        self.edit_button = QPushButton()
        self.edit_button.setIcon(QIcon(self.path_edit))
        self.edit_button.clicked.connect(self.edit_signal)

        self.start_button.clicked.connect(self.emit_signal)
        self.completed.stateChanged.connect(self.emit_checkbox)

        self.bottom_layout.addWidget(self.priority_label)
        self.bottom_layout.addWidget(self.start_button)
        self.bottom_layout.addWidget(self.edit_button)
        self.bottom_layout.setAlignment(Qt.AlignmentFlag.AlignLeft)

        self.body_layout.addWidget(self.completed)
        self.body_layout.addLayout(self.bottom_layout)
        self.widget_layout.addWidget(self.body)
        self.setLayout(self.widget_layout)
        
        self.setAutoFillBackground(True)
        pal = self.palette()
        pal.setColor(QPalette.Window, pal.color(QPalette.AlternateBase).lighter(150))
        self.setPalette(pal)
        self.setStyleSheet("#root{border-radius: 5px}")

    def refresh(self):
        self.l_name = self.name
        if len(self.name) >= 15:
            self.l_name = self.name[:13] + "..."
            
        self.completed.setText(self.l_name)

        self.description = self.description
        self.status = self.status
        self.priority = self.priority
        
        img = QPixmap(self.priority_map[self.priority])
        img = img.scaled(8, 8, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation)
        self.priority_label.setPixmap(img)

    def get_task(self):
        task = Task(self.id, self.name, self.description, self.status, self.priority)
        return task

    def emit_signal(self):
        self.start_signal.emit(self.id) 

    def emit_checkbox(self):
        print("Emitting Signal")
        self.completed.setEnabled(False)
        self.check_signal.emit(self.id) 

    def edit_signal(self):
        self.tedit_signal.emit(self.id)
