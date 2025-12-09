import os
import torch
from ultralytics import YOLO

# ============================================================
# CONFIGURATION
# ============================================================

# Dataset YAML
DATA_YAML = "data/data.yaml"

# Model to train from
MODEL_TYPE = "yolov8m.pt"  # YOLOv8 Large (matches dissertation)

# Run name (folder under runs/detect/)
RUN_NAME = "yolov8l-DronePose-Final"

# Training hyperparameters (as described in dissertation)
EPOCHS_INITIAL = 150         # Full training
EPOCHS_RESUME = 30           # Optional extra training
IMG_SIZE = 640
BATCH_SIZE = 32
PATIENCE = 20                # Early stopping patience

# ============================================================
# TRAINING FUNCTION
# ============================================================

def train_model(epochs=EPOCHS_INITIAL, resume=False):
    
    print(f"📦 Loading base model: {MODEL_TYPE}")
    model = YOLO(MODEL_TYPE)

    # If resuming, ensure checkpoint exists
    if resume:
        run_dir = f"runs/detect/{RUN_NAME}"
        if not os.path.isdir(run_dir):
            raise FileNotFoundError(f"❌ Cannot resume: {run_dir} does not exist.")
        print(f"🔁 Resuming training from: {run_dir}")

    print(f"🚀 Starting training for {epochs} epochs...")

    results = model.train(
        data=DATA_YAML,
        epochs=epochs,
        imgsz=IMG_SIZE,
        batch=BATCH_SIZE,
        project="runs/detect",
        name=RUN_NAME,
        exist_ok=True,
        resume=resume,
        patience=PATIENCE,        # EARLY STOPPING
        workers=4,
        device=0 if torch.cuda.is_available() else "cpu",
    )

    print("\n✅ TRAINING COMPLETE")
    print(f"📁 Run directory: runs/detect/{RUN_NAME}/")
    print(f"🏆 Best weights saved here: runs/detect/{RUN_NAME}/weights/best.pt")

    return results


# ============================================================
# HELPER FUNCTION: Get best model path
# ============================================================

def get_best_model_path():
    """
    Returns full path to the best trained YOLO model.
    """
    return f"runs/detect/{RUN_NAME}/weights/best.pt"


# ============================================================
# MAIN EXECUTION
# ============================================================

if __name__ == "__main__":
    print("🔥 Starting YOLOv8 dissertation-accurate training pipeline...\n")

    # INITIAL TRAINING (150 epochs with early stopping)
    train_model(epochs=EPOCHS_INITIAL)

    # OPTIONAL: Uncomment to resume for extra epochs
    # train_model(epochs=EPOCHS_RESUME, resume=True)
