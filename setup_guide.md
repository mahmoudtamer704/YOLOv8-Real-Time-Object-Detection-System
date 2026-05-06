# 🛠️ Setup & Usage Guide

## 1. Prerequisites
- Python 3.8+
- Windows/Linux/macOS
- ~4GB RAM (works on CPU)

## 2. Installation (2 minutes)

```bash
# Clone or download project
git clone <repo>  # or download ZIP

cd object_detection_yolo

# Create virtual environment (recommended)
python -m venv venv
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt


 
3. Quick Start [

# 🌐 Real-time webcam (Recommended)
python main.py --webcam

# 🖼️ Image detection
python main.py --image "path/to/image.jpg"

# 🎞️ Video processing
python main.py --video "path/to/video.mp4"
]

Full CLI Reference [

python main.py --help
]



Performance Optimization ⚡


# MAX FPS (40+ FPS)
python main.py --webcam --imgsz 416 --conf 0.4

# BALANCED (25-35 FPS)
python main.py --webcam --imgsz 640 --conf 0.25

# HIGH QUALITY (15-25 FPS)
python main.py --webcam --model yolov8s.pt



📊 Model Selection
| Model      | Size | CPU Speed | Quality | Command              |
| ---------- | ---- | --------- | ------- | -------------------- |
| yolov8n.pt | 6MB  | 80ms      | Good    | `--model yolov8n.pt` |
| yolov8s.pt | 21MB | 128ms     | Better  | `--model yolov8s.pt` |
| yolov8m.pt | 26MB | 234ms     | Best    | `--model yolov8m.pt` |

