import sys
from PyQt6.QtWidgets import QApplication, QLabel, QWidget, QVBoxLayout
from PyQt6.QtCore import Qt, QTimer


class Overlay(QWidget):
    """
    Phase 6 — Cognitive Overlay Window
    """

    def __init__(self, message: str, level: str):
        super().__init__()

        self.setWindowTitle("CM Vision")
        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint |
            Qt.WindowType.WindowStaysOnTopHint |
            Qt.WindowType.Tool
        )

        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)

        layout = QVBoxLayout()

        label = QLabel(message)
        label.setWordWrap(True)
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        label.setStyleSheet(self._style_for_level(level))

        layout.addWidget(label)
        self.setLayout(layout)

        self.resize(520, 160)
        self.move(50, 50)

        # Auto-close after 8 seconds
        QTimer.singleShot(8000, self.close)

    def _style_for_level(self, level: str) -> str:
        base = """
            QLabel {
                font-size: 16px;
                padding: 20px;
                border-radius: 12px;
            }
        """

        colors = {
            "HINT": "background-color: rgba(100, 149, 237, 200); color: white;",
            "NUDGE": "background-color: rgba(255, 215, 0, 200); color: black;",
            "WARNING": "background-color: rgba(255, 140, 0, 220); color: white;",
            "BLOCK": "background-color: rgba(220, 20, 60, 220); color: white;",
            "NONE": "background-color: rgba(60, 60, 60, 180); color: white;"
        }

        return base + colors.get(level, colors["NONE"])


def show_overlay(message: str, level: str):
    app = QApplication(sys.argv)
    overlay = Overlay(message, level)
    overlay.show()
    app.exec()
