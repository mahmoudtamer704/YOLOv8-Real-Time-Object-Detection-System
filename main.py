"""
Main entry point for Object Detection System
نقطة البداية الرئيسية للنظام
"""

import argparse  # Handle command-line arguments
from pathlib import Path  # File path handling

from src.image_processor import ImageProcessor  # Image pipeline
from src.video_processor import VideoProcessor  # Video + webcam pipeline
from src.utils import print_system_info  # System info display


def main():
    """
    Main function - application entry point
    تشغيل البرنامج الرئيسي
    """

    # =========================
    # HEADER
    # =========================
    print("🚀 YOLO Object Detection System")
    print("=" * 50)

    # Print system info (CPU / RAM / OS)
    print_system_info()

    # =========================
    # ARGUMENT PARSER
    # =========================
    parser = argparse.ArgumentParser(description="YOLO Object Detection")

    parser.add_argument('--image', '-i', help='Path to input image')  # image mode
    parser.add_argument('--video', '-v', help='Path to video file')   # video mode
    parser.add_argument('--webcam', '-w', action='store_true', help='Use webcam')  # webcam mode
    parser.add_argument('--no-save', action='store_true', help="Don't save outputs")  # disable saving

    args = parser.parse_args()

    # Decide whether to save outputs
    save_outputs = not args.no_save

    # =========================
    # IMAGE MODE
    # =========================
    if args.image:
        processor = ImageProcessor()  # create image processor
        processor.process_image(args.image, save_outputs)

    # =========================
    # VIDEO MODE
    # =========================
    elif args.video:
        processor = VideoProcessor()  # create video processor
        processor.process_video_file(args.video, save_outputs)

    # =========================
    # WEBCAM MODE
    # =========================
    elif args.webcam:
        processor = VideoProcessor()  # create video processor
        processor.process_webcam(save_outputs)

    # =========================
    # HELP MESSAGE
    # =========================
    else:
        print("\n📌 Usage examples:")
        print("  python main.py --image path/to/image.jpg")
        print("  python main.py --video path/to/video.mp4")
        print("  python main.py --webcam")
        print("  python main.py --video video.mp4 --no-save")


# Entry point check
if __name__ == "__main__":
    main()