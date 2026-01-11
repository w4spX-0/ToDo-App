from PySide6.QtWidgets import QApplication
from window import Window
import sys
import os
import json

if not os.path.exists(os.path.expanduser("~/Documents/tasks.json")):
    with open(os.path.expanduser("~/Documents/tasks.json"), "w") as file:
        json.dump([], file)

app = QApplication(sys.argv)
app.setStyle(app.style())
app.setPalette(app.style().standardPalette())
window  = Window()
window.build()
window.show()

app.exec()