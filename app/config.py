from pathlib import Path
import torch

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_DIR = BASE_DIR / "input"
OUTPUT_DIR = BASE_DIR / "output"

DEVICE = "cuda" if torch.cuda.is_available() else "cpu"
PIPELINE_DEVICE = 0 if torch.cuda.is_available() else -1

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}
VIDEO_EXTENSIONS = {".mp4", ".avi", ".mov", ".mkv", ".webm"}
AUDIO_EXTENSIONS = {".wav", ".mp3", ".flac", ".m4a", ".ogg"}
TEXT_EXTENSIONS  = {".txt", ".csv", ".json"}

NSFW_MODEL_NAME  = "Falconsai/nsfw_image_detection"
TEXT_MODEL_NAME  = "unitary/toxic-bert"
WHISPER_MODEL    = "base"

THRESHOLDS = {
    "nsfw_block":    0.78,
    "nsfw_uncertain": 0.22,
    "nsfw_review":   0.10,
    "text_block":    0.80,
    "text_review":   0.50,
    "audio_block":   0.80,
    "audio_review":  0.50,
}

VIDEO_CONFIG = {
    "frame_step": 15,          # sample 1 frame per ~0.5s at 30fps (was 3 = too slow)
    "max_frames": 30,          # hard cap — never check more than 30 frames
    "early_exit_blocked": 3,   # stop early if 3 frames already blocked
    "save_flagged_frames": False,
    "resize_width": 224,
    "resize_height": 224,
}
