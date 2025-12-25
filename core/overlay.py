from PyQt6.QtWidgets import QWidget, QLabel, QVBoxLayout
from PyQt6.QtCore import Qt, QTimer

class Overlay(QWidget):
    def __init__(self, text: str):
        super().__init__(flags=Qt.WindowType.FramelessWindowHint | Qt.WindowType.Tool)

        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setWindowOpacity(0.92)

        label = QLabel(text)
        label.setWordWrap(True)
        label.setStyleSheet("""
            QLabel {
                background: #111827;
                color: white;
                padding: 14px;
                border-radius: 12px;
                font-size: 13px;
            }
        """)

        layout = QVBoxLayout(self)
        layout.addWidget(label)

        self.adjustSize()
        self.move(40, 40)

        QTimer.singleShot(4500, self.close)
