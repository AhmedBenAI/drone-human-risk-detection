from ultralytics import YOLO
import os

DATA_YAML = "data/data.yaml"
MODEL_TYPE = "yolov8l.pt"
RUN_NAME = "yolov8l-Drone-pose"
IMG_SIZE = 640
TEST_IMAGES_DIR = "data/test/images"

def get_best_model_path():
    return f"runs/detect/{RUN_NAME}/weights/best.pt"

def run_inference(model_path, source=TEST_IMAGES_DIR, save=True, conf=0.3):
    model = YOLO(model_path)

    results = model.predict(
        source=source,
        imgsz=IMG_SIZE,
        conf=conf,
        save=save,
        save_txt=True,
        name="inference"
    )

    print(f"\n🧪 Inference complete. Results saved to: runs/detect/inference/")
    return results

if __name__ == "__main__":
    print("🧪 Running inference on test images...")
    run_inference(get_best_model_path(), source=TEST_IMAGES_DIR)
