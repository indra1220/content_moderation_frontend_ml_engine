from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class ModerationResponse:
    file: str
    modality: str
    status: str                        # APPROVED | FLAGGED | BLOCKED
    reason: str
    confidence: float
    violations: List[dict] = field(default_factory=list)
    metadata: Optional[dict] = None
