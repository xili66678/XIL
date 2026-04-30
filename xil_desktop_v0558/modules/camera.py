# -*- coding: utf-8 -*-\n"""摄像?""
import threading
import time

class CameraStream:
    def __init__(self):
        self.cap = None
        self.on = False
        try:
            import cv2
            self.cap = cv2.VideoCapture(0)
            if not self.cap.isOpened():
                self.cap = None
        except:
            pass

    def start(self):
        if not self.cap:
            return
        self.on = True
        threading.Thread(target=self._loop, daemon=True).start()

    def _loop(self):
        while self.on and self.cap and self.cap.isOpened():
            ret, _ = self.cap.read()
            time.sleep(0.05)

    def get_frame(self):
        if self.cap:
            ret, frame = self.cap.read()
            if ret:
                import cv2
                _, buf = cv2.imencode('.jpg', frame)
                return buf.tobytes()
        return None

    def stop(self):
        self.on = False

    def photo(self):
        try:
            import cv2
            ret, frame = self.cap.read()
            if ret:
                cv2.imwrite("xil_photo.jpg", frame)
                return "Photo saved"
        except:
            pass
        return "Camera not ready"
