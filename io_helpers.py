def prepare_scenes(script_text: str, min_len: int = 3):
    lines = [ln.strip() for ln in script_text.splitlines()]
    scenes = [ln for ln in lines if len(ln) >= min_len]
    return scenes

def ensure_size(w:int, h:int):
    # Ensure multiples of 8 for model
    return w - (w % 8), h - (h % 8)
