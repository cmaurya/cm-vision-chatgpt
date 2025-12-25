from PyQt6.QtWidgets import QWidget, QLabel, QVBoxLayout
from PyQt6.QtCore import Qt, QTimer

class OverlayHint(QWidget):
    def __init__(self, text, duration=6000):
        super().__init__()

        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint |
            Qt.WindowType.WindowStaysOnTopHint |
            Qt.WindowType.Tool
        )

        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(18, 14, 18, 14)

        label = QLabel(text)
        label.setWordWrap(True)
        label.setStyleSheet("""
            QLabel {
                color: white;
                font-size: 13px;
            }
        """)

        layout.addWidget(label)

        self.setStyleSheet("""
            QWidget {
                background: rgba(15, 23, 42, 0.92);
                border-radius: 14px;
            }
        """)

        self.adjustSize()

        # auto hide
        QTimer.singleShot(duration, self.close)
