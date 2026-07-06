from transformers import pipeline as hf_pipeline
from app.config import TEXT_MODEL_NAME, PIPELINE_DEVICE


class TextModel:
    def __init__(self):
        self.classifier = hf_pipeline(
            "text-classification",
            model=TEXT_MODEL_NAME,
            device=PIPELINE_DEVICE,
            truncation=True,
            max_length=512
        )

    def predict(self, text: str):
        return self.classifier(text)[0]
