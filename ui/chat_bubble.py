from PyQt5.QtWidgets import QWidget, QLabel, QHBoxLayout, QVBoxLayout
from PyQt5.QtCore import Qt


class ChatBubble(QWidget):
    def __init__(self, text: str, is_user: bool):
        super().__init__()

        self.is_user = is_user

        self.bubble = QLabel(text)
        self.bubble.setWordWrap(True)
        self.bubble.setTextInteractionFlags(Qt.TextSelectableByMouse)

        # Bubble styling
        if is_user:
            self.bubble.setStyleSheet("""
                QLabel {
                    background-color: #2563eb;
                    color: white;
                    padding: 14px 16px;
                    border-radius: 18px;
                    font-size: 13px;
                }
            """)
        else:
            self.bubble.setStyleSheet("""
                QLabel {
                    background-color: #1f2937;
                    color: #e5e7eb;
                    padding: 14px 16px;
                    border-radius: 18px;
                    font-size: 13px;
                }
            """)

        # Limit bubble width to ~75% of chat area
        self.bubble.setMaximumWidth(720)

        outer = QHBoxLayout(self)
        outer.setContentsMargins(10, 4, 10, 4)

        if is_user:
            outer.addStretch()
            outer.addWidget(self.bubble)
        else:
            outer.addWidget(self.bubble)
            outer.addStretch()
