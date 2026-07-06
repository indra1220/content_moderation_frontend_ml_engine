import cv2
import numpy as np


def compute_frame_diff(prev_frame, curr_frame) -> float:
    prev_gray = cv2.cvtColor(prev_frame, cv2.COLOR_BGR2GRAY)
    curr_gray = cv2.cvtColor(curr_frame, cv2.COLOR_BGR2GRAY)
    return float(np.mean(cv2.absdiff(prev_gray, curr_gray)))


def is_scene_change(prev_frame, curr_frame, threshold: float = 15.0) -> bool:
    return compute_frame_diff(prev_frame, curr_frame) >= threshold
