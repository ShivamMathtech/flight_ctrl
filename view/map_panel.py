# view/map_panel.py

from PyQt6.QtWidgets import QWidget, QLabel, QVBoxLayout
from PyQt6.QtCore import Qt


class MapPanel(QWidget):
    def __init__(self):
        super().__init__()

        self.layout = QVBoxLayout()

        self.map_label = QLabel("Tactical Map Area")
        self.map_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.map_label.setStyleSheet("background-color: #222; color: cyan;")

        self.layout.addWidget(self.map_label)
        self.setLayout(self.layout)

    def update_position(self, x, y):
        self.map_label.setText(f"Drone Position: X={x:.2f}, Y={y:.2f}")