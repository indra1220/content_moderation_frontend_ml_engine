from dataclasses import dataclass
from typing import Optional


@dataclass
class TextInput:
    text: str
    language: str = "en"


@dataclass
class ImageInput:
    file_path: str


@dataclass
class AudioInput:
    file_path: str


@dataclass
class VideoInput:
    file_path: str


@dataclass
class MultimodalInput:
    file_path: str
    modalities: Optional[list] = None
