import torch
print(f"PyTorch Version: {torch.__version__}")
print(f"ROCm Available: {torch.cuda.is_available()}")
if torch.cuda.is_available():
    print(f"Device Name: {torch.cuda.get_device_name(0)}")
else:
    print("Error: GPU not found. Please ensure that your system has a compatible AMD GPU and that ROCm is properly installed.")
