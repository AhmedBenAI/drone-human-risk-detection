# app.py

import threading

from flask import Flask, Response, jsonify, render_template, request

from core.config import get
from core.stream import VideoStream
from core.models import ModelManager
from core.inference import generate_frames

app = Flask(__name__)

SOURCE = get("video_source")
CONF_DEFAULT = get("confidence_threshold")
IOU_DEFAULT = get("iou_threshold")
USE_GPU = get("use_gpu")
IMGSZ_DEFAULT = get("imgsz")
ENCODER_DEFAULT = get("encoder")

model_manager = ModelManager()
device = model_manager.device

stream = VideoStream(SOURCE).start()

settings_lock = threading.Lock()
settings_state = {
    "conf": CONF_DEFAULT,
    "iou": IOU_DEFAULT,
    "imgsz": IMGSZ_DEFAULT,
    "encoder": ENCODER_DEFAULT,
    "risk_score": 0,     
    "risk_level": "low"  
}



@app.route("/")
def index():
    return render_template(
        "index.html",
        device=device,
        model_path=model_manager.get_current_name(),
        video_source=SOURCE,
        default_conf=CONF_DEFAULT,
        default_iou=IOU_DEFAULT,
        default_imgsz=IMGSZ_DEFAULT,
        default_encoder=ENCODER_DEFAULT,
    )


@app.route("/video_feed")
def video_feed():
    return Response(
        generate_frames(model_manager, stream, device, settings_state),
        mimetype="multipart/x-mixed-replace; boundary=frame",
    )


@app.route("/models", methods=["GET"])
def list_models():
    return jsonify({
        "models": model_manager.list_models(),
        "current": model_manager.get_current_name()
    })


@app.route("/select_model", methods=["POST"])
def select_model():
    data = request.get_json(force=True)
    name = data.get("name")
    if not name:
        return jsonify({"error": "name is required"}), 400
    model_manager.set_current(name)
    return jsonify({"ok": True, "current": model_manager.get_current_name()})


@app.route("/settings", methods=["POST"])
def update_settings():
    data = request.get_json(force=True)
    with settings_lock:
        if "conf" in data:
            settings_state["conf"] = float(data["conf"])
        if "iou" in data:
            settings_state["iou"] = float(data["iou"])
        if "imgsz" in data:
            settings_state["imgsz"] = int(data["imgsz"])
        if "encoder" in data:
            settings_state["encoder"] = str(data["encoder"]).lower()
    return jsonify({"ok": True, "settings": settings_state})


@app.route("/stats")
def stats():
    return jsonify({
        "fps": round(stream.fps, 1),
        "device": device,
        "source": SOURCE,
        "current_model": model_manager.get_current_name(),
        "score": settings_state.get("risk_score", 0),
        "risk": settings_state.get("risk_level", "low")
    })



if __name__ == "__main__":
    print(f"[INFO] Device: {device}")
    print(f"[INFO] Video source: {SOURCE}")
    app.run(host="0.0.0.0", port=5000, debug=False)
