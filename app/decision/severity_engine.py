def get_severity(status: str, confidence: float) -> str:
    if status == "BLOCKED" and confidence >= 90.0:
        return "CRITICAL"
    if status == "BLOCKED":
        return "HIGH"
    if status == "FLAGGED":
        return "MEDIUM"
    return "LOW"
