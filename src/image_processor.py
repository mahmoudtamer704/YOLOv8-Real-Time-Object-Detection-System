"""
Image Processing Module - CENTERED WINDOW
معالجة الصور باستخدام YOLO
"""

import cv2  # OpenCV for image handling
import tkinter as tk  # Used to get screen size for centering window
from pathlib import Path  # For file path handling

from .detector import YOLODetector  # Import main detection class
from .config import OUTPUTS_DIR  # Output directory config


class ImageProcessor:
    def __init__(self):
        """Initialize image processor"""
        self.detector = YOLODetector()  # Load YOLO detector instance

    def _create_centered_window(self, window_name, width, height):
        """Create centered window for better UI experience"""

        # Create temporary Tkinter root to get screen size
        root = tk.Tk()
        screen_width = root.winfo_screenwidth()  # screen width
        screen_height = root.winfo_screenheight()  # screen height
        root.destroy()

        # Limit window size for better display
        win_width = min(width + 100, 1200)
        win_height = min(height + 150, 800)

        # Calculate center position
        x_pos = (screen_width - win_width) // 2
        y_pos = (screen_height - win_height) // 2

        # Create OpenCV window
        cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)

        # Move window to center
        cv2.moveWindow(window_name, x_pos, y_pos)

        # Resize window to image size
        cv2.resizeWindow(window_name, width, height)

    def process_image(self, image_path: str, save_output: bool = True):
        """
        Process a single image using YOLO
        معالجة صورة واحدة وكشف الأجسام داخلها
        """

        image_path = Path(image_path)  # Convert to Path object

        # Check if image exists
        if not image_path.exists():
            raise FileNotFoundError(f"❌ Image not found: {image_path}")

        print(f"🖼️ Processing image: {image_path}")

        # Read image from disk
        frame = cv2.imread(str(image_path))

        # Validate image loading
        if frame is None:
            raise ValueError("❌ Could not read image!")

        # Get image dimensions
        height, width = frame.shape[:2]
        print(f"📏 Image size: {width}x{height}")

        # Run YOLO detection
        detections = self.detector.detect(frame)

        print(f"✅ Found {len(detections)} target objects")

        # Draw bounding boxes and labels
        result_frame = self.detector.draw_detections(frame, detections)

        # =========================
        # DISPLAY RESULT WINDOW
        # =========================

        window_name = "YOLO Image Detection - CENTERED"

        # Create centered window
        self._create_centered_window(window_name, width, height)

        # Show result image
        cv2.imshow(window_name, result_frame)

        print("⌨️ Press any key to close...")

        # Wait for user input
        cv2.waitKey(0)

        # Close all windows
        cv2.destroyAllWindows()

        # =========================
        # SAVE OUTPUT IMAGE
        # =========================
        if save_output:
            filename = image_path.stem  # get file name without extension
            output_path = OUTPUTS_DIR / f"processed_{filename}.jpg"

            # Save processed image
            success = cv2.imwrite(str(output_path), result_frame)

            if success:
                print(f"💾 Saved: {output_path}")
            else:
                print("⚠️ Save failed")

        return result_frame, detections