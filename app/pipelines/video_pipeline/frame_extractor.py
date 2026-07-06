import cv2
import os
from pathlib import Path
from app.config import VIDEO_CONFIG, OUTPUT_DIR


def extract_frames(video_path: str) -> tuple:
    video_name    = Path(video_path).stem.strip()
    output_folder = str(OUTPUT_DIR / "frames" / video_name)
    os.makedirs(output_folder, exist_ok=True)

    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        raise RuntimeError(f"Cannot open video: {video_path}")

    fps          = cap.get(cv2.CAP_PROP_FPS) or 1.0
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT) or 0)
    frame_step   = VIDEO_CONFIG.get("frame_step", 15)
    max_frames   = VIDEO_CONFIG.get("max_frames", 30)

    frame_index = 0
    saved_count = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            break
        if frame_index % frame_step == 0 and saved_count < max_frames:
            cv2.imwrite(os.path.join(output_folder, f"frame_{frame_index:05d}.jpg"), frame)
            saved_count += 1
            if saved_count >= max_frames:
                break
        frame_index += 1

    cap.release()

    return output_folder, {
        "fps":               fps,
        "total_frames":      total_frames,
        "frames_extracted":  saved_count,
        "frame_step":        frame_step,
        "duration_seconds":  round(total_frames / fps, 2) if fps > 0 else 0.0,
    }
