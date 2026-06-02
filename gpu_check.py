import torch

print("CUDA Available:", torch.cuda.is_available())

if torch.cuda.is_available():
    print("\nGPU Information:")
    print("GPU Name:", torch.cuda.get_device_name(0))
    print("GPU Memory (GB):", round(torch.cuda.get_device_properties(0).total_memory / 1024**3, 2))
    print("CUDA Version:", torch.version.cuda)
    print("PyTorch Version:", torch.__version__)
else:
    print("\nNo CUDA GPU detected - CPU only")
