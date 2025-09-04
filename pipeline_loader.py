from diffusers import StableDiffusionPipeline
import torch
import os

MODEL_ID = os.environ.get('SD_MODEL', 'runwayml/stable-diffusion-v1-5')

def load_pipeline():
    device = 'cuda' if torch.cuda.is_available() else 'cpu'
    # Use float32 on CPU to avoid CUDA-only float16 issues
    pipe = StableDiffusionPipeline.from_pretrained(MODEL_ID, torch_dtype=torch.float32)
    pipe = pipe.to(device)
    return pipe
