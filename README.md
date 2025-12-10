# 🛩️ Drone-Based Human Localization & Crime Risk Detection (YOLOv8)

This repository implements a full end-to-end computer vision pipeline for analyzing **aerial drone footage** to support **human localization and potential crime scene detection**.

The system is designed to operate on footage captured from a **flying drone**, combining object detection and visual risk cues to identify high-risk situations in real time.

- Live video streaming (Webcam, RTMP, video files)  
- Multi-model switching  
- Dynamic resolution and inference controls  
- A forensic **risk-scoring system** (low / potential / danger)  
- A theme engine with multiple modern UI themes  
- Performance-optimized inference (GPU or CPU encoding)  
- A dissertation/report documenting the project  

All scripts for training, evaluating, and deploying the model are included.  
**Important:** Users must update `core/config.py` with their own file paths and settings before running the dashboard.

---

## 📂 Repository Structure

```
drone-human-risk-detection/
│
├── dashboard/                     # Real-time inference dashboard
│   ├── app.py                     # Flask backend + API + streaming
│   ├── core/
│   │   ├── inference.py           # YOLO inference + risk scoring + MJPEG
│   │   ├── stream.py              # Video streaming manager
│   │   ├── model_manager.py       # Multi-model loader/switcher
│   │   ├── encoding.py            # JPEG encoding (CPU/GPU)
│   │   ├── config.py              # USER MUST UPDATE THIS FILE
│   ├── static/
│   │   ├── css/style.css          # Dashboard UI & theme system
│   │   └── js/ui.js               # Controls, theming, live updates
│   ├── templates/index.html       # Web dashboard
│   └── models/                    # (User-provided YOLO models)
│
├── training/                      # YOLOv8 training pipeline
│   ├── train.py                   # Full training script
│   ├── evaluate.py                # Metrics evaluation
│   ├── inferance.py               # Sample inference tests
│   ├── manual-board.py            # Dataset inspection helper
│   ├── test-version.py            # GPU/environment validation
│   └── data/                      # (NOT INCLUDED)
│
├── paper/
│   └── report.pdf                 # Dissertation/report
│
├── requirements.txt               # Unified environment for dashboard + training
└── README.md                      # This file
```

---

## ⚠️ Dataset & Models Not Included

The dataset and trained models are **not included** due to:

### 🧑‍🤝‍🧑 Ethical restrictions  
Drone footage contains identifiable human figures; redistribution violates ethics approvals and privacy guidelines.

### 📝 Academic licensing  
The dataset used during training cannot be redistributed.

### 🔐 Model confidentiality  
Trained YOLO weights may embed patterns from sensitive data.

### 💾 Storage limitations  
The dataset and full checkpoints exceed GitHub storage limits.

To train your own models, place a YOLOv8 dataset into:

```
training/data/
```

With the format:

```
data/
├── train/images/
├── train/labels/
├── val/images/
├── val/labels/
├── test/images/
└── test/labels/
└── data.yaml
```

---

## 🧠 YOLOv8 Training Pipeline

This project includes:

- `train.py` — YOLOv8 training  
- `evaluate.py` — mAP, precision/recall, confusion matrix  
- `inferance.py` — run inference tests  
- `manual-board.py` — visualize dataset samples  
- `test-version.py` — validate GPU availability  

Example training command:

```bash
python train.py --epochs 60 --imgsz 640 --batch 16 --device 0
```

---

# 🖥️ Real-Time Drone Dashboard

The dashboard enables real-time drone-based monitoring with:

- Live video object detection  
- Multi-model switching  
- Live FPS & device monitoring  
- Real-time updating risk scoring  
- Dynamic themes & layout  

---

## 🚨 Forensic Risk Scoring System (Real-Time)

A 0–100 score is calculated per frame using:

Classes:
- `Blood`
- `Lying`
- `Sitting`
- `Standing`

Rules:
- High-confidence **blood ≥ 0.8** → danger score ≥ 80  
- Lying increases base risk  
- Blood multiplies risk when combined with lying  
- Scores clamped 0–100  

Risk categories:
- **0–29** → LOW  
- **30–59** → POTENTIAL  
- **60–100** → DANGER  

Displayed in:
- **Risk Banner above video feed**  
- **Status panel on the right**  

---

## 🎛️ Dashboard Features

### Live Detection Controls
- Switch models instantly  
- Modify resolution (320–960)  
- Modify confidence & IoU  
- Switch encoder (CPU/GPU)  
- Real-time FPS display  

### UI Features
- Multiple full custom themes  
- Animated theme carousel  
- Glass + modern aesthetic  
- Responsive on mobile  

### Supported Inputs
```
0               → default webcam  
1               → external webcam  
video.mp4       → local video file  
rtmp://...      → live RTMP stream  
```

---

# 🚀 Running the Dashboard

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Update Configuration  
**IMPORTANT:**  
Modify `dashboard/core/config.py` with:

- Your model directory
- Your default model
- Your default video source
- Resolution defaults  
- Encoder defaults  

### 3. Add models  
Place `.pt` files into:

```
dashboard/models/
```

### 4. Start the dashboard
```bash
cd dashboard
python app.py
```

Then open:

```
http://127.0.0.1:5000
```

---

# 📄 Dissertation  
Located in:

```
paper/report.pdf
```

---

# 🧪 Reproducibility

This repository fully reproduces the system **when provided a dataset with these class names**:

```
['Blood', 'Lying', 'Sitting', 'Standing']
```

Included:
- Training code  
- Deployment code  
- Dashboard UI  
- Risk engine  

Not included:
- Dataset  
- Trained weights  

---

If you'd like a **PDF version**, **short GitHub-friendly version**, or a **ZIP of the full project**, just say so.
