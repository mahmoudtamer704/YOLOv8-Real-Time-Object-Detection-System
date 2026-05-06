"""
YOLO Object Detection Package
حزمة كشف الأجسام باستخدام YOLO
"""

__version__ = "1.0.0"
__author__ = "YOLO Object Detection System"

# Safe imports for package usage
try:
    # Import main classes for easy access
    from .detector import YOLODetector
    from .image_processor import ImageProcessor
    from .video_processor import VideoProcessor
    from .config import MODEL_NAME, CONFIDENCE_THRESHOLD, TARGET_CLASSES
except ImportError:
    # Fallback when running file directly
    pass


__all__ = [
    "YOLODetector",
    "ImageProcessor",
    "VideoProcessor",
    "MODEL_NAME",
    "CONFIDENCE_THRESHOLD",
    "TARGET_CLASSES"
]