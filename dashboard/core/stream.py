# core/stream.py

import cv2
import time
import threading

class VideoStream:
    def __init__(self, source):
        self.source = source
        self.cap = None
        self.frame = None
        self.lock = threading.Lock()
        self.stop = False
        self.fps = 0.0
        self.thread = None

    def open_capture(self):
        if str(self.source).isdigit():
            return cv2.VideoCapture(int(self.source))
        return cv2.VideoCapture(self.source)

    def start(self):
        self.thread = threading.Thread(target=self.update, daemon=True)
        self.thread.start()
        return self

    def update(self):
        prev_time = time.time()
        frame_count = 0

        while not self.stop:
            if self.cap is None or not self.cap.isOpened():
                print(f"[INFO] Opening source: {self.source}")
                self.cap = self.open_capture()
                time.sleep(0.2)
                continue

            ret, frame = self.cap.read()

            if not ret:
                if not str(self.source).startswith("rtmp://"):
                    time.sleep(0.01)
                    continue
                print("[WARN] RTMP stream lost — reconnecting...")
                self.cap.release()
                self.cap = None
                time.sleep(1)
                continue

            with self.lock:
                self.frame = frame

            frame_count += 1
            now = time.time()
            if now - prev_time >= 1.0:
                self.fps = frame_count / (now - prev_time)
                frame_count = 0
                prev_time = now

        if self.cap:
            self.cap.release()

    def read(self):
        with self.lock:
            return None if self.frame is None else self.frame.copy()

    def stop_stream(self):
        self.stop = True
        if self.thread:
            self.thread.join()
