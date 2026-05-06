"""
Main YOLO Detector Class
الكلاس الرئيسي لكشف الأجسام باستخدام YOLO
"""

from ultralytics import YOLO  # Import YOLO model from ultralytics
from src.config import MODEL_PATH, CONFIDENCE_THRESHOLD, TARGET_CLASSES  # Load config values
import cv2  # OpenCV for image processing
import numpy as np  # NumPy for array handling


class YOLODetector:
    def __init__(self, model_path: str = None):
        """
        Initialize YOLO detector
        تهيئة الموديل وتحميله
        """
        self.model_path = str(model_path or MODEL_PATH)  # Set model path
        self.model = None  # Placeholder for model object
        self.load_model()  # Load model at startup

    def load_model(self):
        """Load YOLO model into memory"""
        try:
            print("🔄 Loading YOLO model...")  # Loading message
            self.model = YOLO(self.model_path)  # Load trained YOLO model
            print("✅ YOLO model loaded successfully!")  # Success message
        except Exception as e:
            raise RuntimeError(f"❌ Failed to load model: {e}")  # Error handling

    def detect(self, frame: np.ndarray) -> list:
        """
        Run object detection on a frame
        تنفيذ الكشف على صورة واحدة
        """
        if self.model is None:
            raise RuntimeError("Model not loaded!")  # Safety check

        # Run inference (prediction)
        results = self.model(
            frame,
            conf=CONFIDENCE_THRESHOLD,  # confidence threshold filter
            imgsz=416,  # input image size (optimized for CPU)
            verbose=False  # disable logs for speed
        )

        detections = []  # store results

        for result in results:
            boxes = result.boxes  # detected bounding boxes
            if boxes is None:
                continue  # skip if no detections

            for box in boxes:
                # Extract bounding box coordinates
                x1, y1, x2, y2 = box.xyxy[0].cpu().numpy().astype(int)

                confidence = float(box.conf[0].cpu().numpy())  # confidence score
                class_id = int(box.cls[0].cpu().numpy())  # class ID

                # Filter only target classes
                if class_id not in TARGET_CLASSES:
                    continue

                # Save detection result
                detections.append({
                    "bbox": [x1, y1, x2, y2],  # bounding box
                    "class_id": class_id,  # class index
                    "class_name": TARGET_CLASSES[class_id],  # class name
                    "confidence": confidence  # confidence score
                })

        return detections  # return all detections

    def draw_detections(self, frame: np.ndarray, detections: list) -> np.ndarray:
        """
        Draw bounding boxes and labels on frame
        رسم النتائج على الصورة
        """

        # Colors for different classes
        colors = {
            0: (0, 255, 0),      # person (green)
            2: (0, 0, 255),      # car (red)
            63: (255, 0, 255),   # laptop (purple)
            67: (255, 255, 0)    # cell phone (yellow)
        }

        for d in detections:
            x1, y1, x2, y2 = d["bbox"]  # box coordinates
            cls_id = d["class_id"]  # class id
            name = d["class_name"]  # class name
            conf = d["confidence"]  # confidence value

            color = colors.get(cls_id, (255, 255, 255))  # default color if not found

            # Draw rectangle around object
            cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)

            # Create label text
            label = f"{name} {conf:.2f}"

            # Get text size for background box
            (w, h), _ = cv2.getTextSize(
                label, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2
            )

            # Draw label background
            cv2.rectangle(frame, (x1, y1 - h - 8), (x1 + w, y1), color, -1)

            # Draw label text
            cv2.putText(
                frame,
                label,
                (x1, y1 - 5),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 0, 0),
                2
            )

        return frame  # return annotated frame