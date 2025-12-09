import torch
import torchvision

print("Torch version:", torch.__version__)
print("Torch CUDA available:", torch.cuda.is_available())
print("Torchvision version:", torchvision.__version__)
print("Torch CUDA device count:", torch.cuda.device_count())
import numpy
print(numpy.__version__)