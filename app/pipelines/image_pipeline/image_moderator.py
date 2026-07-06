from pathlib import Path
from PIL import Image
from typing import Union

from app.pipelines.image_pipeline.image_loader import load_image
from app.pipelines.image_pipeline.image_preprocessor import preprocess_image
from app.pipelines.image_pipeline.image_rules import build_image_scores
from app.decision.decision_engine import decide_image


def moderate_image(
    image_source: Union[str, Path, Image.Image],
    model_manager,
    file_name: str = "image"
) -> dict:
    nsfw_model = model_manager.get_image_model()

    try:
        if isinstance(image_source, (str, Path)):
            image = load_image(str(image_source))
            display_name = Path(image_source).name
        else:
            image = image_source
            display_name = file_name

        image = preprocess_image(image)
        raw_results = nsfw_model.predict(image)
        scores = build_image_scores(raw_results)
        status, reason, confidence = decide_image(scores["nsfw_score"])

        return {
            "file": display_name,
            "modality": "image",
            "status": status,
            "reason": reason,
            "confidence": round(confidence * 100, 2),
            "scores": {"nsfw": round(scores["nsfw_score"] * 100, 2)},
            "top_label": scores["nsfw_label"]
        }

    except Exception as e:
        return {
            "file": file_name,
            "modality": "image",
            "status": "BLOCKED",
            "reason": f"Inference error — fail closed: {e}",
            "confidence": 0.0,
            "scores": {"nsfw": 0.0},
            "top_label": "error"
        }
