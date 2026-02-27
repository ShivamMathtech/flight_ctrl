# view/control_panel.py

from PyQt6.QtWidgets import QWidget, QVBoxLayout, QPushButton
from PyQt6.QtCore import pyqtSignal


class ControlPanel(QWidget):

    arm_clicked = pyqtSignal()
    takeoff_clicked = pyqtSignal()
    land_clicked = pyqtSignal()

    def __init__(self):
        super().__init__()

        self.layout = QVBoxLayout()

        self.arm_button = QPushButton("Arm")
        self.takeoff_button = QPushButton("Takeoff")
        self.land_button = QPushButton("Land")

        self.layout.addWidget(self.arm_button)
        self.layout.addWidget(self.takeoff_button)
        self.layout.addWidget(self.land_button)

        self.setLayout(self.layout)

        # Emit signals
        self.arm_button.clicked.connect(self.arm_clicked.emit)
        self.takeoff_button.clicked.connect(self.takeoff_clicked.emit)
        self.land_button.clicked.connect(self.land_clicked.emit)