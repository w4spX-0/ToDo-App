from PySide6.QtWidgets import QApplication
from window import Window
import sys

app = QApplication(sys.argv)
app.setStyle(app.style())
app.setPalette(app.style().standardPalette())
window  = Window()
window.build()
window.show()

app.exec()