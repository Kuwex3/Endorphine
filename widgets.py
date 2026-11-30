from PySide6.QtWidgets import QLabel, QWidget, QVBoxLayout, QPushButton, QSlider, QCheckBox, QHBoxLayout
from PySide6.QtGui import QPixmap
from PySide6.QtCore import Qt

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.label = QLabel("Endorphine")
        self.resize(400, 550)
        self.setMinimumSize(400, 550)
        self.setMaximumSize(600, 750)

        self.back_button = QPushButton("⏮")
        self.play_button = QPushButton("▶")
        self.pause_button = QPushButton("⏸")
        self.next_button = QPushButton("⏭")

        self.volume_slider = QSlider(Qt.Orientation.Vertical)
        self.timeline_slider = QSlider(Qt.Orientation.Horizontal)

        self.modeButton = QCheckBox("^")

        self.cover = QLabel()
        pixmap = QPixmap("./cover.png")
        scaled = pixmap.scaled(300, 300, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation)
        self.cover.setPixmap(scaled)

        objects = [self.label, self.back_button, self.play_button, self.pause_button, self.next_button, self.volume_slider, self.timeline_slider, self.cover, self.modeButton]

        layout = QVBoxLayout()
        for obj in objects:
            layout.addWidget(obj)
        self.setLayout(layout)