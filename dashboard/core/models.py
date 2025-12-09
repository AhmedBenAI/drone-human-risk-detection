# core/models.py

from pathlib import Path
from typing import Dict

import torch
from ultralytics import YOLO

from .config import get

class ModelManager:
    def __init__(self):
        self.model_dir = Path(get("model_dir"))
        self.use_gpu = get("use_gpu")
        self.device = "cuda" if (self.use_gpu and torch.cuda.is_available()) else "cpu"
        self.models: Dict[str, YOLO] = {}
        self.current_name: str | None = None  # type: ignore

        self._scan_and_load_initial()

    def _scan_and_load_initial(self):
        if not self.model_dir.exists():
            raise RuntimeError(f"Model directory not found: {self.model_dir}")

        pt_files = sorted([p for p in self.model_dir.glob("*.pt") if p.is_file()])
        if not pt_files:
            raise RuntimeError(f"No .pt model files found in directory: {self.model_dir}")

        first = pt_files[0]
        self.current_name = first.name
        self.models[self.current_name] = self._load_model(first)
        print(f"[INFO] Loaded default model: {self.current_name}")

    def _load_model(self, path: Path) -> YOLO:
        print(f"[INFO] Loading model: {path}")
        model = YOLO(str(path))
        model.to(self.device)
        if self.device == "cuda":
            try:
                model.model.half()
                print(f"[INFO] FP16 enabled for {path.name}")
            except Exception as e:
                print(f"[WARN] Could not enable FP16: {e}")
        return model

    def list_models(self):
        if not self.model_dir.exists():
            return list(self.models.keys())
        pt_files = sorted([p.name for p in self.model_dir.glob("*.pt") if p.is_file()])
        if not pt_files and self.current_name:
            return [self.current_name]
        return pt_files

    def set_current(self, name: str):
        if name in self.models:
            self.current_name = name
            print(f"[INFO] Switched to cached model: {name}")
            return

        candidate = self.model_dir / name
        if candidate.exists():
            self.models[name] = self._load_model(candidate)
            self.current_name = name
            print(f"[INFO] Switched to new model: {name}")
        else:
            print(f"[WARN] Model file not found: {candidate}")

    def get_current(self) -> YOLO:
        if not self.current_name:
            raise RuntimeError("No model is currently loaded.")
        return self.models[self.current_name]

    def get_current_name(self) -> str:
        return self.current_name or ""
