from core.recorder import ScreenRecorder


class CMVisionController:
    def __init__(self, update_status, update_episode_count):
        self.recorder = None
        self.update_status = update_status
        self.update_episode_count = update_episode_count
        self.episodes = 0

    def start_recording(self, project_name, interval):
        self.episodes = 0
        self.recorder = ScreenRecorder(
            project_name=project_name,
            interval=interval,
            on_capture=self._on_capture
        )
        self.recorder.start()
        self.update_status("recording")

    def stop_recording(self):
        if self.recorder:
            self.recorder.stop()
            self.recorder = None
        self.update_status("idle")

    def _on_capture(self, filepath):
        self.episodes += 1
        self.update_episode_count(self.episodes)
