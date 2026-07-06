from app.models.image.nsfw_model import ImageModel
from app.models.text.text_model import TextModel


class ModelManager:
    def __init__(self):
        self._image_model = None
        self._text_model  = None

    def get_image_model(self) -> ImageModel:
        if self._image_model is None:
            print("Loading image model...")
            self._image_model = ImageModel()
        return self._image_model

    def get_text_model(self) -> TextModel:
        if self._text_model is None:
            print("Loading text model...")
            self._text_model = TextModel()
        return self._text_model
