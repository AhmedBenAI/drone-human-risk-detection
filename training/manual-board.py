import pandas as pd
import matplotlib.pyplot as plt

def plot_yolo_results(results_path):
    # Load results.txt as DataFrame (tab separated)
    df = pd.read_csv(results_path, sep='\t')

    # Plot training and validation losses
    plt.figure(figsize=(12, 6))
    plt.plot(df['epoch'], df['train/box_loss'], label='Train Box Loss')
    plt.plot(df['epoch'], df['train/cls_loss'], label='Train Class Loss')
    plt.plot(df['epoch'], df['train/dfl_loss'], label='Train DFL Loss')
    plt.plot(df['epoch'], df['val/box_loss'], label='Val Box Loss')
    plt.plot(df['epoch'], df['val/cls_loss'], label='Val Class Loss')
    plt.plot(df['epoch'], df['val/dfl_loss'], label='Val DFL Loss')
    plt.xlabel('Epoch')
    plt.ylabel('Loss')
    plt.title('YOLOv8 Losses')
    plt.legend()
    plt.grid(True)
    plt.show()

    # Plot mAP metrics
    plt.figure(figsize=(12, 6))
    plt.plot(df['epoch'], df['metrics/mAP_0.5'], label='mAP@0.5')
    plt.plot(df['epoch'], df['metrics/mAP_0.5:0.95'], label='mAP@0.5:0.95')
    plt.xlabel('Epoch')
    plt.ylabel('mAP')
    plt.title('YOLOv8 mAP metrics')
    plt.legend()
    plt.grid(True)
    plt.show()

# Usage: Update path as needed
plot_yolo_results('runs/detect/yolov8l-Drone-pose/results.txt')
