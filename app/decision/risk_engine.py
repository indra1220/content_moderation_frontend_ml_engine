def assess_risk(result: dict) -> str:
    status = result.get("status", "APPROVED")
    confidence = float(result.get("confidence", 0.0))

    if status == "BLOCKED" and confidence >= 80.0:
        return "CRITICAL"
    if status == "BLOCKED":
        return "HIGH"
    if status == "FLAGGED":
        return "MEDIUM"
    return "LOW"
