"""
Webcam + Video Processing (FINAL VERSION)
- ESC to exit
- Smooth real-time YOLO detection
- Clean + stable performance
"""

import cv2
import time
import tkinter as tk
from pathlib import Path
from src.detector import YOLODetector
from src.config import OUTPUTS_DIR


class VideoProcessor:
    def __init__(self):
        """Initialize YOLO detector once"""
        self.detector = YOLODetector()

    # =========================
    # 🎥 VIDEO FILE PROCESSING
    # =========================
    def process_video_file(self, video_path: str, save_output: bool = True):

        video_path = Path(video_path)

        if not video_path.exists():
            print("❌ Video not found!")
            return

        cap = cv2.VideoCapture(str(video_path))

        if not cap.isOpened():
            print("❌ Cannot open video")
            return

        fps = cap.get(cv2.CAP_PROP_FPS)
        w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

        print(f"🎥 Processing video: {video_path.name}")

        out = None
        if save_output:
            output_path = OUTPUTS_DIR / f"processed_{video_path.stem}.mp4"
            fourcc = cv2.VideoWriter_fourcc(*"mp4v")
            out = cv2.VideoWriter(str(output_path), fourcc, fps, (w, h))

        prev_time = 0

        while True:
            ret, frame = cap.read()
            if not ret:
                break

            detections = self.detector.detect(frame)
            result = self.detector.draw_detections(frame, detections)

            # FPS
            curr_time = time.time()
            fps_display = 1 / (curr_time - prev_time) if prev_time > 0 else 0
            prev_time = curr_time

            cv2.putText(result, f"FPS: {fps_display:.1f}",
                        (20, 40),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.8,
                        (0, 255, 0),
                        2)

            cv2.imshow("YOLO Video", result)

            if out:
                out.write(result)

            # =========================
            # ESC KEY TO EXIT
            # =========================
            key = cv2.waitKey(1) & 0xFF
            if key == 27:  # ESC
                break

        cap.release()
        if out:
            out.release()

        cv2.destroyAllWindows()
        print("✅ Video processing completed")

    # =========================
    # 📹 WEB CAM PROCESSING
    # =========================
    def process_webcam(self, save_output: bool = True):

        cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

        if not cap.isOpened():
            print("❌ Cannot open webcam")
            return

        # 📏 Camera resolution
        w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

        # 🖥️ Screen size
        root = tk.Tk()
        sw = root.winfo_screenwidth()
        sh = root.winfo_screenheight()
        root.destroy()

        win_w = int(sw * 0.8)
        win_h = int(sh * 0.8)

        x = (sw - win_w) // 2
        y = (sh - win_h) // 2

        cv2.namedWindow("YOLO Webcam", cv2.WINDOW_NORMAL)
        cv2.resizeWindow("YOLO Webcam", win_w, win_h)
        cv2.moveWindow("YOLO Webcam", x, y)

        print("📹 Webcam started... Press ESC to quit")

        # 🎥 Video Writer
        out = None
        if save_output:
            output_path = OUTPUTS_DIR / "webcam_output.mp4"
            fourcc = cv2.VideoWriter_fourcc(*"mp4v")
            out = cv2.VideoWriter(str(output_path), fourcc, 20.0, (w, h))
            print(f"💾 Saving to: {output_path}")

        prev_time = 0

        while True:
            ret, frame = cap.read()
            if not ret:
                break

            detections = self.detector.detect(frame)
            result = self.detector.draw_detections(frame, detections)

            # FPS
            curr_time = time.time()
            fps = 1 / (curr_time - prev_time) if prev_time > 0 else 0
            prev_time = curr_time

            cv2.putText(result, f"FPS: {fps:.1f}",
                        (20, 40),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.8,
                        (0, 255, 0),
                        2)

            cv2.imshow("YOLO Webcam", result)

            # ✅ حفظ الفيديو
            if out:
                out.write(result)

            # ESC
            if cv2.waitKey(1) & 0xFF == 27:
                break

        cap.release()

        if out:
            out.release()
            print("💾 Webcam video saved!")

        cv2.destroyAllWindows()
        print("✅ Webcam closed successfully")