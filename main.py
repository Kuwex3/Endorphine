from PySide6.QtWidgets import QApplication
from PySide6.QtMultimedia import QMediaPlayer
from PySide6.QtMultimedia import QAudioOutput
from PySide6.QtCore import QUrl

from widgets import MainWindow

app = QApplication()

player = QMediaPlayer()
output = QAudioOutput()

window = MainWindow()

player.setAudioOutput(output)

player.setSource(QUrl.fromLocalFile("song.mp3"))
output.setVolume(-100)
player.play()

window.setStyleSheet("""
    QWidget {
        background-color: #1e1e2e;
        color: #cdd6f4;
    }
    QPushButton {
        background-color: #313244;
        border: none;
        border-radius: 24px;
        font-size: 20px;
    }
    QPushButton:hover {
        background-color: #45475a;
    }
    QPushButton:pressed {
        background-color: #585b70;
    }
""")

window.show()
app.exec()