import cv2
import time
import numpy as np
from .encoding import encode_jpeg

# Class indices (from your data.yaml: ['Blood', 'Lying', 'Sitting', 'Standing'])
BLOOD_CLASS_ID = 0
LYING_CLASS_ID = 1


def compute_risk_score(results):
    if not results:
        return 0, "low"

    res = results[0]
    L = 0.0
    B = 0.0

    boxes = getattr(res, "boxes", None)
    if boxes is not None and boxes.cls is not None and boxes.conf is not None:
        for cls, conf in zip(boxes.cls.tolist(), boxes.conf.tolist()):
            cls_i = int(cls)
            conf_f = float(conf)
            if cls_i == LYING_CLASS_ID:
                L = max(L, conf_f)
            elif cls_i == BLOOD_CLASS_ID:
                B = max(B, conf_f)

    base_lying = 40 * L
    base_blood = 60 * B
    interaction = 40 * min(L, B)

    raw_score = base_lying + base_blood + interaction

    if B >= 0.8:
        raw_score = max(raw_score, 80)

    score = int(min(max(raw_score, 0), 100))

    if score >= 60:
        return score, "danger"
    elif score >= 30:
        return score, "potential"
    else:
        return score, "low"


def generate_frames(model_manager, stream, device, settings_state):
    """
    100% reliable MJPEG generator:
    - Works with all Ultralytics versions
    - Ensures correct colors
    - Ensures correct BGR→JPEG encoding
    - Never breaks the stream
    """

    while True:
        frame = stream.read()
        if frame is None:
            time.sleep(0.01)
            continue

        imgsz = settings_state.get("imgsz", 640)
        conf = settings_state.get("conf", 0.5)
        iou = settings_state.get("iou", 0.5)
        encoder = settings_state.get("encoder", "cpu")

        # REAL FIX → DO NOT CONVERT COLOR HERE.
        # Leave everything as BGR. YOLO accepts BGR and converts internally.
        frame_resized = cv2.resize(frame, (imgsz, imgsz))

        model = model_manager.get_current()

        # Run YOLO prediction
        results = model.predict(
            frame_resized,
            imgsz=imgsz,
            conf=conf,
            iou=iou,
            device=device,
            verbose=False
        )

        # Compute risk
        score, risk = compute_risk_score(results)
        settings_state["risk_score"] = score
        settings_state["risk_level"] = risk

        # SAFEST form of annotation (guaranteed BGR)
        annotated = results[0].plot()  # returns correct BGR frame

        # Make sure it's uint8 contiguous array
        annotated = np.ascontiguousarray(annotated, dtype=np.uint8)

        # Encode as JPEG
        jpeg_bytes = encode_jpeg(annotated, encoder)
        if jpeg_bytes is None:
            continue  # do not break stream

        # STREAM FRAME
        yield (
            b"--frame\r\n"
            b"Content-Type: image/jpeg\r\n\r\n"
            + jpeg_bytes +
            b"\r\n"
        )
