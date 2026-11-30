from PySide6.QtWidgets import QLabel, QWidget, QVBoxLayout, QPushButton, QSlider, QCheckBox, QHBoxLayout
from PySide6.QtGui import QPixmap
from PySide6.QtCore import Qt

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.resize(400, 550)
        self.setMinimumSize(400, 550)
        self.setMaximumSize(600, 750)

        self.endorphineText = QLabel("Endorphine")

        self.cover = QLabel()
        pixmap = QPixmap("./cover.png")
        scaled = pixmap.scaled(300, 300, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation)
        self.cover.setPixmap(scaled)

        self.songname = QLabel("Artist - Song")

        self.back_button = QPushButton("⏮")
        self.play_button = QPushButton("▶")
        self.pause_button = QPushButton("⏸")
        self.next_button = QPushButton("⏭")

        self.volume_slider = QSlider(Qt.Orientation.Vertical)
        self.timeline_slider = QSlider(Qt.Orientation.Horizontal)

        self.mode_button = QCheckBox("^")

        headerLine = QHBoxLayout()
        headerLine.addStretch()
        headerLine.addWidget(self.endorphineText)
        headerLine.addStretch()

        centerLine = QHBoxLayout()
        centerLine.addStretch()
        centerLine.addWidget(self.cover)
        centerLine.addWidget(self.volume_slider)
        centerLine.addStretch()

        bottomLine = QHBoxLayout()
        bottomLine.addStretch()
        bottomLine.addWidget(self.back_button)
        bottomLine.addWidget(self.play_button)
        bottomLine.addWidget(self.pause_button)
        bottomLine.addWidget(self.next_button)
        bottomLine.addWidget(self.mode_button)
        bottomLine.addStretch()

        self.songname.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        
        layout = QVBoxLayout()
        layout.addLayout(headerLine)
        layout.addLayout(centerLine)
        layout.addWidget(self.songname)
        layout.addWidget(self.timeline_slider)
        layout.addLayout(bottomLine)
        self.setLayout(layout)