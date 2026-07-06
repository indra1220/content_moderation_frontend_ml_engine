from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class ModerationOutput:
    file: str
    modality: str
    status: str
    reason: str
    confidence: float
    severity: str = "LOW"
    escalated: bool = False
    violations: List[dict] = field(default_factory=list)
    metadata: Optional[dict] = None
