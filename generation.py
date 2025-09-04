import os
from PIL import Image
from utils.pipeline_loader import load_pipeline
from utils.io_helpers import prepare_scenes, ensure_size
import math

ASPECT_PRESETS = {
    '1920x1080': (1920, 1080),
    '2560x1440': (2560, 1440),
    '3840x2160': (3840, 2160),
    '1536x864': (1536, 864),
}

# Lazy init pipeline to speed up imports on HF build
_PIPE = None
def get_pipe():
    global _PIPE
    if _PIPE is None:
        _PIPE = load_pipeline()
    return _PIPE

def generate_images(script_text, reference_image_path=None, count=8, resolution='1920x1080',
                    steps=24, cfg=6.0, seed=42, negative_prompt=''):
    scenes = prepare_scenes(script_text)
    scenes = scenes[:int(count)]
    w, h = ASPECT_PRESETS.get(resolution, (1920,1080))
    w, h = ensure_size(w, h)
    pipe = get_pipe()
    results = []
    for i, scene in enumerate(scenes, start=1):
        prompt = f"{scene}, ultra-realistic, cinematic, photorealistic"
        try:
            output = pipe(prompt=prompt, guidance_scale=cfg, num_inference_steps=steps, height=h, width=w)
            img = output.images[0]
        except Exception as e:
            from PIL import ImageDraw
            img = Image.new('RGB', (w,h), color=(240,240,240))
            draw = ImageDraw.Draw(img)
            draw.text((50,50), f"Generation error: {str(e)[:200]}", fill='black')
        results.append(img)
    return results
