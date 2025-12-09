# core/encoding.py

import cv2

try:
    import nvjpeg  # type: ignore
    HAS_NVJPEG = True
except Exception:
    HAS_NVJPEG = False

def encode_jpeg_cpu(image):
    ret, buf = cv2.imencode(".jpg", image)
    if not ret:
        return None
    return buf.tobytes()

def encode_jpeg_gpu(image):
    if not HAS_NVJPEG:
        return encode_jpeg_cpu(image)
    try:
        # Placeholder: fall back to OpenCV for now.
        ret, buf = cv2.imencode(".jpg", image)
        if not ret:
            return None
        return buf.tobytes()
    except Exception:
        return encode_jpeg_cpu(image)

def encode_jpeg(image, mode: str):
    mode = (mode or "cpu").lower()
    if mode == "gpu":
        return encode_jpeg_gpu(image)
    return encode_jpeg_cpu(image)
