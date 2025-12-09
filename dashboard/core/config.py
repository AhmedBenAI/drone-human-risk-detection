# core/config.py

# Source for video:
# "0" -> default webcam
# "1" -> second webcam, etc.
# "sample.mp4" -> video file
# "rtmp://..." -> RTMP stream

CONFIG = {
    "video_source": "0",   # Webcam default

    # Directory containing YOLO model files (.pt)
    # Example: "../AI/YOLOV8-DRONE"
    "model_dir": "../AI/YOLOV8-DRONE/models",

    # Default thresholds
    "confidence_threshold": 0.5,
    "iou_threshold": 0.5,

    # Hardware config
    "use_gpu": True,

    # Default input size (square)
    "imgsz": 640,

    # JPEG encoder preference: "cpu" or "gpu"
    "encoder": "cpu",
}

def get(key):
    return CONFIG[key]

def all():
    return CONFIG
