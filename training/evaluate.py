from ultralytics import YOLO
import os

DATA_YAML = "data/data.yaml"
MODEL_TYPE = "yolov8l.pt"
RUN_NAME = "yolov8l-Drone-pose"
IMG_SIZE = 640
TEST_IMAGES_DIR = "data/test/images"

def get_best_model_path():
    return f"runs/detect/{RUN_NAME}/weights/best.pt"

def evaluate_model(model_path):
    model = YOLO(model_path)
    metrics = model.val(data=DATA_YAML)

    print("\n📊 Evaluation Results:")
    print(f"mAP@0.5:     {metrics.box.map50:.4f}")
    print(f"mAP@0.5:0.95:{metrics.box.map:.4f}")
    print(f"Precision:   {metrics.box.precision:.4f}")
    print(f"Recall:      {metrics.box.recall:.4f}")
    print("Confusion matrix and plots saved to: runs/val/exp/")

if __name__ == "__main__":
    print("📊 Evaluating after initial training...")
    evaluate_model(get_best_model_path())
