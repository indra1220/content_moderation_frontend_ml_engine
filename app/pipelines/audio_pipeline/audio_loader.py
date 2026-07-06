from pathlib import Path
from app.config import AUDIO_EXTENSIONS


def load_audio(audio_path: str) -> str:
    path = Path(audio_path).resolve()

    if not path.exists():
        raise FileNotFoundError(f"Audio file not found: {audio_path}")
    if not path.is_file():
        raise ValueError(f"Path is not a file: {audio_path}")
    if path.suffix.lower() not in AUDIO_EXTENSIONS:
        raise ValueError(f"Unsupported audio format: {path.suffix}")

    return str(path)
