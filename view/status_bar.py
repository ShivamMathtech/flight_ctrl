# view/status_bar.py

from PyQt6.QtWidgets import QWidget, QHBoxLayout, QLabel
from PyQt6.QtCore import Qt


class StatusBar(QWidget):
    def __init__(self):
        super().__init__()

        self.layout = QHBoxLayout()
        self.layout.setAlignment(Qt.AlignmentFlag.AlignLeft)

        self.battery_label = QLabel("Battery: 100%")
        self.signal_label = QLabel("Signal: 100%")
        self.mode_label = QLabel("Mode: IDLE")
        self.gps_label = QLabel("GPS: OK")

        self.layout.addWidget(self.battery_label)
        self.layout.addWidget(self.signal_label)
        self.layout.addWidget(self.mode_label)
        self.layout.addWidget(self.gps_label)

        self.setLayout(self.layout)

    def update_status(self, battery, signal, mode):
        self.battery_label.setText(f"Battery: {battery:.1f}%")
        self.signal_label.setText(f"Signal: {signal:.1f}%")
        self.mode_label.setText(f"Mode: {mode}")