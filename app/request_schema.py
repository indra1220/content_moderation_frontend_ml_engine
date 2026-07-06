from dataclasses import dataclass
from typing import Optional


@dataclass
class ModerationRequest:
    file_path: str
    modality: Optional[str] = None   # text | image | video | audio | multimodal
    metadata: Optional[dict] = None
