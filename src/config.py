"""
Configuration file for YOLO Object Detection System
التكوينات الأساسية لنظام كشف الأجسام باستخدام YOLO
"""

import os  # System operations (not heavily used هنا بس احتياطي)
from pathlib import Path  # Handle paths in clean way


# =========================
# MODEL CONFIGURATION
# =========================
# You can change the model below based on your needs:
# - yolov8n.pt → Fast (recommended for low CPU devices)
# - yolov8s.pt → Balanced accuracy and speed
# - yolov8m.pt → Higher accuracy but slower

MODEL_NAME = "yolov8s.pt"  # YOLO model (small version = balance speed/accuracy)

CONFIDENCE_THRESHOLD = 0.25# Minimum confidence to accept detection

# Target classes only (filtering unnecessary objects)
TARGET_CLASSES = {
    0: "person",        # Human detection
    2: "car",           # Vehicle detection
    67: "cell phone",   # Mobile phone detection
    73: "laptop"       # Laptop detection
}


# =========================
# PROJECT PATHS
# =========================

BASE_DIR = Path(__file__).parent.parent  # Project root directory

OUTPUTS_DIR = BASE_DIR / "outputs"  # Folder to save results (images/videos)

WEIGHTS_DIR = BASE_DIR / "weights"  # Folder for YOLO model weights

MODEL_PATH = WEIGHTS_DIR / MODEL_NAME  # Full path to model file


# =========================
# CREATE FOLDERS IF NOT EXIST
# =========================

OUTPUTS_DIR.mkdir(exist_ok=True)  # Create outputs folder if missing
WEIGHTS_DIR.mkdir(exist_ok=True)   # Create weights folder if missing


# =========================
# DISPLAY SETTINGS
# =========================

FONT_SCALE = 0.7       # Text size for labels
FONT_THICKNESS = 2     # Thickness of text
BOX_THICKNESS = 2      # Thickness of bounding boxes