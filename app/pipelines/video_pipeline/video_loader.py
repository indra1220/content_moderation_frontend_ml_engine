from pathlib import Path
import cv2
from app.config import VIDEO_EXTENSIONS


def load_video(video_path: str):
    path = Path(video_path)
    if not path.exists():
        raise FileNotFoundError(f"Video not found: {video_path}")
    if path.suffix.lower() not in VIDEO_EXTENSIONS:
        raise ValueError(f"Unsupported video format: {path.suffix}")
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        raise RuntimeError(f"Could not open video: {video_path}")
    return cap


def get_video_metadata(cap) -> dict:
    fps = cap.get(cv2.CAP_PROP_FPS) or 1.0
    frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT) or 0)
    return {
        "fps": fps,
        "frame_count": frame_count,
        "duration_seconds": round(frame_count / fps, 2) if fps > 0 else 0.0
    }
