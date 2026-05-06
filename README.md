YOLO Object Detection System

This project is an Object Detection system built using Python, YOLOv8, and OpenCV.

The system detects objects in images, videos, and real-time webcam feed. It is designed to be fast and lightweight to run on CPU devices.

Project Description

The goal of this project is to build a computer vision system that can detect specific objects inside images and videos with good accuracy and speed.

The system uses a pre-trained YOLO model trained on COCO dataset.

It can detect the following objects:

Person
Car
Cell Phone
Laptop
Technologies Used
Python
YOLOv8 (Ultralytics)
OpenCV
PyTorch
NumPy
Project Features
Real-time object detection
Image processing support
Video processing support
Webcam live detection
Bounding boxes with confidence score
Save output results automatically
How to Run

Install dependencies:
pip install -r requirements.txt

Run image detection:
python main.py --image path/to/image.jpg

Run video detection:
python main.py --video path/to/video.mp4

Run webcam:
python main.py --webcam

Model Selection

You can change the model in config.py:

yolov8n.pt → Fast (recommended for CPU)
yolov8s.pt → Balanced speed and accuracy
yolov8m.pt → Higher accuracy but slower
Output

All results are saved inside the outputs folder.

Notes
The project is optimized to run on CPU.
Code is modular and easy to modify.
Each file has clear responsibilities.
Author

Tamer Mahmoud
Computer Vision Project