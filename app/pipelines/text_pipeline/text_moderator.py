from app.config import THRESHOLDS
from app.pipelines.text_pipeline.text_preprocessor import normalize_text

# Module-level singleton — loaded once, reused for every request
_classifier = None


def _get_classifier():
    global _classifier
    if _classifier is None:
        from transformers import pipeline as hf_pipeline
        from app.config import TEXT_MODEL_NAME, PIPELINE_DEVICE
        _classifier = hf_pipeline(
            "text-classification",
            model=TEXT_MODEL_NAME,
            device=PIPELINE_DEVICE,
            truncation=True,
            max_length=512,
        )
    return _classifier


def moderate_text(text: str) -> dict:
    normalized = normalize_text(text)
    classifier = _get_classifier()

    try:
        result = classifier(normalized)[0]
        label  = result["label"].lower()
        score  = float(result["score"])
    except Exception as e:
        return {"status": "BLOCKED", "reason": f"Inference error: {e}",
                "confidence": 0.0, "label": "error"}

    block_threshold  = THRESHOLDS["text_block"]
    review_threshold = THRESHOLDS["text_review"]

    if "toxic" in label and score >= block_threshold:
        status = "BLOCKED"
        from app.pipelines.text_pipeline.text_rules import classify_violations
        v = classify_violations(normalized)
        reason = v['reason'] if v['reason'] else "Toxic content detected"
    elif "toxic" in label and score >= review_threshold:
        status = "FLAGGED"
        from app.pipelines.text_pipeline.text_rules import classify_violations
        v = classify_violations(normalized)
        reason = v['reason'] if v['reason'] else "Potentially harmful content"
    else:
        status = "APPROVED"
        reason = "No violation detected"

    return {
        "status":           status,
        "reason":           reason,
        "confidence":       round(score, 4),
        "label":            label,
        "normalized_text":  normalized,
    }
