from PyQt6.QtWidgets import QApplication
from gui.dashboard import CampusTrackDashboard
import sys


app = QApplication(sys.argv)

window = CampusTrackDashboard()
window.show()

sys.exit(app.exec())