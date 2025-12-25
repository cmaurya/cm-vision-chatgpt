# UI package for CM Vision
def __init__(self):
    super().__init__()

    # ---------- WINDOW ----------
    self.setWindowTitle("CM Vision — Desktop Cognitive Agent")
    self.resize(1500, 900)

    # ---------- STATE ----------
    self.is_recording = False
    self.capture_interval = 60  # seconds
    self.current_project_id = "PASTE_PROJECT_UUID_HERE"

    # ---------- TIMER ----------
    self.timer = QTimer()
    self.timer.timeout.connect(self.capture_screenshot)

    # ---------- FILE SYSTEM ----------
    os.makedirs("screenshots", exist_ok=True)

    # ---------- ROOT ----------
    root = QWidget()
    self.setCentralWidget(root)

    self.main = QVBoxLayout(root)
    self.main.setContentsMargins(30, 20, 30, 20)
    self.main.setSpacing(18)

    # ---------- UI BUILD ----------
    self._header()
    self._project_bar()
    self._recording_bar()
    self._tabs()
    self._chat_input()

    # ---------- LOAD CHAT ----------
    self.load_chat_history()

    # ---------- STYLE ----------
    self._apply_style()
