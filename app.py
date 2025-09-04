import os
import gradio as gr
from PIL import Image
from utils.generation import generate_images, ASPECT_PRESETS

DEFAULT_NEG = "low quality, worst quality, blurry, extra fingers, watermark, logo, distorted anatomy"

def run_tool(script, reference_image, count, resolution, steps, cfg, seed, neg_prompt):
    # reference_image is accepted by UI but may be ignored on CPU builds (see README)
    results = generate_images(
        script_text=script,
        reference_image_path=reference_image.name if reference_image is not None else None,
        count=int(count),
        resolution=resolution,
        steps=int(steps),
        cfg=float(cfg),
        seed=int(seed),
        negative_prompt=neg_prompt or DEFAULT_NEG
    )
    return results

with gr.Blocks(title="Akasa — Bulk Visual Generator (HF-ready)") as demo:
    gr.Markdown("""# Akasa — Bulk Visual Generator (HF-ready)
    **Paste script (one scene per line) → Generate bulk 16:9 images.**
    """)
    with gr.Row():
        script = gr.Textbox(label="Script (one scene per line)", lines=12, placeholder="Orange mama cat cooks soup...\nKitten brings herbs...")
        ref = gr.File(label="Reference Image (optional)")
    with gr.Row():
        count = gr.Slider(1, 200, value=8, step=1, label="Number of images (scenes)")
        resolution = gr.Dropdown(choices=list(ASPECT_PRESETS.keys()), value="1920x1080", label="Resolution (16:9)")
    with gr.Row():
        steps = gr.Slider(10, 40, value=24, step=1, label="Steps")
        cfg = gr.Slider(1.0, 12.0, value=6.0, step=0.5, label="CFG")
        seed = gr.Number(value=42, precision=0, label="Seed")
    negative = gr.Textbox(label="Negative Prompt", value=DEFAULT_NEG)
    run = gr.Button("Generate Batch")
    gallery = gr.Gallery(label="Generated Images", show_label=True, columns=4, height=400)
    run.click(run_tool, inputs=[script, ref, count, resolution, steps, cfg, seed, negative], outputs=[gallery])
if __name__ == '__main__':
    demo.launch()
