from transformers import pipeline as hf_pipeline
from app.config import NSFW_MODEL_NAME, PIPELINE_DEVICE


class ImageModel:
    def __init__(self):
        self.classifier = hf_pipeline(
            "image-classification",
            model=NSFW_MODEL_NAME,
            device=PIPELINE_DEVICE
        )

    def predict(self, image):
        return self.classifier(image)
