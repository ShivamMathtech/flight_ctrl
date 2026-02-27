# view/main_window.py

from PyQt6.QtWidgets import QMainWindow, QWidget, QGridLayout
from view.status_bar import StatusBar
from view.video_panel import VideoPanel
from view.telemetry_panel import TelemetryPanel
from view.control_panel import ControlPanel
from view.map_panel import MapPanel


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Tactical Drone Simulator")

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        self.layout = QGridLayout()

        # Panels
        self.status_bar = StatusBar()
        self.video_panel = VideoPanel()
        self.telemetry_panel = TelemetryPanel()
        self.control_panel = ControlPanel()
        self.map_panel = MapPanel()

        # Layout positioning
        self.layout.addWidget(self.status_bar, 0, 0, 1, 3)
        self.layout.addWidget(self.video_panel, 1, 0)
        self.layout.addWidget(self.map_panel, 1, 1)
        self.layout.addWidget(self.telemetry_panel, 2, 0)
        self.layout.addWidget(self.control_panel, 2, 1)

        central_widget.setLayout(self.layout)