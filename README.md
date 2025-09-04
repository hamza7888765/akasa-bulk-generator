# Akasa — HF-ready Bulk Visual Generator

This package is prepared to be uploaded to a **Hugging Face Space (Gradio)**.
Upload the ZIP contents (root files + `utils/` folder) to your Space's Files tab and commit.

Important notes:
- This app uses `diffusers` and will download a Stable Diffusion model on first run.
- Free Hugging Face Spaces often run on CPU only — image generation on CPU is very slow and may time out.
- Reference-image based identity/style locking (IP-Adapter) is **not enabled** in this HF CPU-ready package.
  Use a GPU-enabled Space or Colab for full style-lock features.
- To deploy:
  1. Create a new HF Space (Gradio, CPU).
  2. Upload these files (do NOT upload the top-level zip; upload its contents).
  3. Commit and wait for the build to finish.
  4. Open the App tab and test.

Usage:
- Paste your script (one sentence per line).
- Optionally upload a reference image (file input accepted but may be ignored on CPU builds).
- Choose number of images, resolution, steps, CFG, seed.
- Click Generate Batch and wait.

Troubleshooting:
- If the build fails, check the logs in the Space -> Settings -> Hardware; try enabling a GPU if available.
- For a reliable experience, run this repo in Google Colab with GPU or on a GPU-enabled HF Space.
