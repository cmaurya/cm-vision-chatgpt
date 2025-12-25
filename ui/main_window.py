from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QPushButton, QComboBox, QTabWidget,
    QTextEdit, QLineEdit
)
from PyQt6.QtCore import Qt, QTimer, QThread, pyqtSignal
from PyQt6.QtGui import (
    QGuiApplication,
    QTextCursor,
    QTextCharFormat,
    QColor,
    QFont
)
from datetime import datetime
import os
import google.generativeai as genai

from core.chat_repository import load_chat, save_message
from core.context_builder import build_context


# =========================
# STREAMING GEMINI WORKER
# =========================
class GeminiStreamWorker(QThread):
    chunk = pyqtSignal(str)
    finished = pyqtSignal()

    def __init__(self, model, prompt):
        super().__init__()
        self.model = model
        self.prompt = prompt

    def run(self):
        try:
            stream = self.model.generate_content(
                self.prompt,
                stream=True
            )
            for part in stream:
                if part.text:
                    self.chunk.emit(part.text)
        except Exception as e:
            self.chunk.emit(f"\n[Gemini error: {e}]")
        self.finished.emit()


# =========================
# MAIN WINDOW
# =========================
class CMVisionMainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("CM Vision — Desktop Cognitive Agent")
        self.resize(1500, 900)

        genai.configure(api_key="AIzaSyClDPosLmW2FNvq2uVeIupemV6AvubWD1s")
        self.model = genai.GenerativeModel("gemini-2.5-flash")

        self.timer = QTimer()
        self.timer.timeout.connect(self.capture_screenshot)

        os.makedirs("screenshots", exist_ok=True)

        root = QWidget()
        self.setCentralWidget(root)
        self.main = QVBoxLayout(root)
        self.main.setContentsMargins(30, 20, 30, 20)
        self.main.setSpacing(18)

        self._header()
        self._project_bar()
        self._recording_bar()
        self._tabs()
        self._chat_input()
        self._apply_style()

        self.project.currentTextChanged.connect(self.load_chat_history)
        self.load_chat_history(self.project.currentText())

        self._stream_cursor = None

    # ================= UI =================

    def _header(self):
        title = QLabel("CM VISION")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("font-size:28px;font-weight:700;")

        subtitle = QLabel("Contextual Cognitive Agent")
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle.setStyleSheet("color:#8aa0c8;")

        self.main.addWidget(title)
        self.main.addWidget(subtitle)

    def _project_bar(self):
        bar = QHBoxLayout()

        self.project = QComboBox()
        self.project.addItems(["E-commerce App"])
        self.project.setFixedWidth(220)

        bar.addWidget(QLabel("Project"))
        bar.addWidget(self.project)
        bar.addStretch()
        bar.addWidget(QPushButton("+ New Project"))

        self.main.addLayout(bar)

    def _recording_bar(self):
        row = QHBoxLayout()

        self.state_lbl = QLabel("• Paused")
        self.state_lbl.setStyleSheet("color:#f5c542")

        self.interval_input = QLineEdit("60")
        self.interval_input.setFixedWidth(60)
        self.interval_input.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.record_btn = QPushButton("START")
        self.record_btn.clicked.connect(self.toggle_recording)
        self.record_btn.setStyleSheet("background:#2ecc71;")

        row.addWidget(self.state_lbl)
        row.addStretch()
        row.addWidget(QLabel("Interval (s)"))
        row.addWidget(self.interval_input)
        row.addWidget(self.record_btn)

        self.main.addLayout(row)

    def _tabs(self):
        self.tabs = QTabWidget()

        self.context = QTextEdit()
        self.context.setReadOnly(True)

        self.chat = QTextEdit()
        self.chat.setReadOnly(True)

        self.tabs.addTab(self.context, "Context")
        self.tabs.addTab(self.chat, "Chat")
        self.tabs.addTab(QTextEdit(), "Memory")
        self.tabs.addTab(QTextEdit(), "Alerts")

        self.main.addWidget(self.tabs, stretch=1)

    def _chat_input(self):
        row = QHBoxLayout()

        self.input = QLineEdit()
        self.input.setPlaceholderText("Ask CM Vision…")
        self.input.returnPressed.connect(self.send_msg)

        send = QPushButton("Send")
        send.clicked.connect(self.send_msg)

        row.addWidget(self.input)
        row.addWidget(send)
        self.main.addLayout(row)

    # ================= CHAT RENDERING =================

    def _insert_block(self, text, color="#e5e7eb", bold=False):
        cursor = self.chat.textCursor()
        cursor.movePosition(QTextCursor.MoveOperation.End)

        fmt = QTextCharFormat()
        fmt.setForeground(QColor(color))
        fmt.setFont(
            QFont(
                "Segoe UI",
                12,
                QFont.Weight.Bold if bold else QFont.Weight.Normal
            )
        )

        cursor.insertText(text + "\n", fmt)
        self.chat.setTextCursor(cursor)

    def _append_message(self, role, text):
        if role == "user":
            self._insert_block("You", color="#60a5fa", bold=True)
            self._insert_block(text)
        else:
            self._insert_block("CM Vision", color="#4ade80", bold=True)
            self._insert_block(text)

        self._insert_block("")

    # ================= CHAT FLOW =================

    def load_chat_history(self, project_name):
        self.chat.clear()
        for role, content in load_chat(project_name) or []:
            self._append_message(role, content)

    def send_msg(self):
        txt = self.input.text().strip()
        if not txt:
            return

        project = self.project.currentText()
        self.input.clear()

        self._append_message("user", txt)
        save_message(project, "user", txt)

        self._insert_block("CM Vision", color="#4ade80", bold=True)

        cursor = self.chat.textCursor()
        cursor.movePosition(QTextCursor.MoveOperation.End)
        self._stream_cursor = cursor

        context = build_context(project, txt)
        if isinstance(context, dict):
            context = context.get("text", "")

        self.worker = GeminiStreamWorker(self.model, context)
        self.worker.chunk.connect(self._stream_chunk)
        self.worker.finished.connect(
            lambda: save_message(project, "assistant", self._stream_cursor.block().text())
        )
        self.worker.start()

    def _stream_chunk(self, text):
        fmt = QTextCharFormat()
        fmt.setForeground(QColor("#e5e7eb"))
        fmt.setFont(QFont("Segoe UI", 12))

        self._stream_cursor.insertText(text, fmt)
        self.chat.setTextCursor(self._stream_cursor)

    # ================= SCREENSHOT =================

    def toggle_recording(self):
        if not self.timer.isActive():
            self.timer.start(int(self.interval_input.text()) * 1000)
            self.state_lbl.setText("• Recording")
            self.state_lbl.setStyleSheet("color:#4ade80")
            self.record_btn.setText("STOP")
            self.record_btn.setStyleSheet("background:#ef4444;")
        else:
            self.timer.stop()
            self.state_lbl.setText("• Paused")
            self.state_lbl.setStyleSheet("color:#f5c542")
            self.record_btn.setText("START")
            self.record_btn.setStyleSheet("background:#2ecc71;")

    def capture_screenshot(self):
        screen = QGuiApplication.primaryScreen()
        if not screen:
            return
        pixmap = screen.grabWindow(0)
        path = f"screenshots/ss_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        pixmap.save(path)
        self.context.append(f"[Captured] {path}")

    # ================= STYLE =================

    def _apply_style(self):
        self.setStyleSheet("""
        QWidget {
            background: #060b1a;
            color: #e5e7eb;
            font-size: 13px;
        }

        QComboBox, QLineEdit {
            background: #0f172a;
            border-radius: 8px;
            padding: 6px;
        }

        QPushButton {
            background: #1f2937;
            border-radius: 8px;
            padding: 8px 14px;
        }

        QPushButton:hover {
            background: #374151;
        }

        QTabWidget::pane {
            border: none;
        }

        QTabBar::tab {
            background: #0f172a;
            color: #94a3b8;
            padding: 8px 18px;
            margin-right: 6px;
            border-radius: 8px;
        }

        QTabBar::tab:selected {
            background: #2563eb;
            color: #ffffff;
            font-weight: 600;
        }

        QTextEdit {
            background: #020617;
            border-radius: 12px;
            padding: 14px;
        }

        QScrollBar:vertical {
            width: 10px;
            background: transparent;
        }

        QScrollBar::handle:vertical {
            background: #334155;
            border-radius: 5px;
            min-height: 40px;
        }
        """)
