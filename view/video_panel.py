# view/video_panel.py

from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel
from PyQt6.QtCore import Qt


class VideoPanel(QWidget):
    def __init__(self):
        super().__init__()

        self.layout = QVBoxLayout()

        self.video_label = QLabel("Live Camera Feed")
        self.video_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.video_label.setStyleSheet("background-color: black; color: lime;")

        self.layout.addWidget(self.video_label)
        self.setLayout(self.layout)

    def update_frame(self, text="Camera Active"):
        self.video_label.setText(text)