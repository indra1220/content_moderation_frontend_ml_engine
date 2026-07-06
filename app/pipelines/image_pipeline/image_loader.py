from pathlib import Path
from PIL import Image
from app.config import IMAGE_EXTENSIONS


def load_image(image_path: str) -> Image.Image:
    path = Path(image_path)
    if not path.exists():
        raise FileNotFoundError(f"Image not found: {image_path}")
    if path.suffix.lower() not in IMAGE_EXTENSIONS:
        raise ValueError(f"Unsupported image format: {path.suffix}")
    with Image.open(path) as img:
        return img.convert("RGB")
