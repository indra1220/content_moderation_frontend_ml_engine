from app.config import VIDEO_CONFIG


def should_sample(frame_index: int, frame_step: int) -> bool:
    return frame_index % frame_step == 0
