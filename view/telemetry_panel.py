# view/telemetry_panel.py

from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel


class TelemetryPanel(QWidget):
    def __init__(self):
        super().__init__()

        self.layout = QVBoxLayout()

        self.altitude_label = QLabel("Altitude: 0 m")
        self.speed_label = QLabel("Speed: 0 m/s")
        self.orientation_label = QLabel("Orientation: 0,0,0")

        self.layout.addWidget(self.altitude_label)
        self.layout.addWidget(self.speed_label)
        self.layout.addWidget(self.orientation_label)

        self.setLayout(self.layout)

    def update_telemetry(self, altitude, speed, orientation):
        self.altitude_label.setText(f"Altitude: {altitude:.2f} m")
        self.speed_label.setText(f"Speed: {speed:.2f} m/s")
        self.orientation_label.setText(
            f"Orientation: {orientation[0]:.2f}, "
            f"{orientation[1]:.2f}, "
            f"{orientation[2]:.2f}"
        )