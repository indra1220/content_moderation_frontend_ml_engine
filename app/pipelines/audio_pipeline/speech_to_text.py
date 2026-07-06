import whisper
from app.config import WHISPER_MODEL


class WhisperTranscriber:
    _instance = None
    _model = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def _load(self):
        if self._model is None:
            self._model = whisper.load_model(WHISPER_MODEL)

    def transcribe(self, audio_path: str) -> str:
        self._load()
        result = self._model.transcribe(audio_path)
        return result["text"].strip()
