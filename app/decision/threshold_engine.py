from app.config import THRESHOLDS


def get_thresholds() -> dict:
    return THRESHOLDS.copy()


def is_blocked(score: float, key: str) -> bool:
    return score >= THRESHOLDS.get(key, 1.0)


def is_review(score: float, key: str) -> bool:
    return score >= THRESHOLDS.get(key, 1.0)
