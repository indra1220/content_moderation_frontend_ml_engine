from app.config import THRESHOLDS


def decide_image(nsfw_score: float) -> tuple:
    if nsfw_score >= THRESHOLDS["nsfw_block"]:
        return "BLOCKED", "Explicit sexual content detected", nsfw_score
    if nsfw_score >= THRESHOLDS["nsfw_uncertain"]:
        return "BLOCKED", "Potential sexual or suggestive content", nsfw_score
    if nsfw_score >= THRESHOLDS["nsfw_review"]:
        return "FLAGGED", "Low-confidence suggestive signal", nsfw_score
    if nsfw_score > 0.0:
        return "APPROVED", "No unsafe content detected", nsfw_score
    return "FLAGGED", "No NSFW signal detected — manual review recommended", 0.0


def decide_text(score: float, label: str) -> tuple:
    if "toxic" in label and score >= THRESHOLDS["text_block"]:
        return "BLOCKED", "Toxic content detected", score
    if "toxic" in label and score >= THRESHOLDS["text_review"]:
        return "FLAGGED", "Potentially toxic content", score
    return "APPROVED", "No violation detected", score


def decide_audio(score: float, label: str) -> tuple:
    return decide_text(score, label)
