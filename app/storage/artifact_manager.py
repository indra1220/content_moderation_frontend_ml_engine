import shutil
import os
from pathlib import Path
from app.config import OUTPUT_DIR


def save_artifact(src_path: str, name: str) -> str:
    dest = OUTPUT_DIR / "artifacts" / name
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src_path, dest)
    return str(dest)


def artifact_exists(name: str) -> bool:
    return (OUTPUT_DIR / "artifacts" / name).exists()
