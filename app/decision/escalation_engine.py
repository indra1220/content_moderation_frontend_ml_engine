def should_escalate(result: dict) -> bool:
    return result.get("status") == "BLOCKED" and float(result.get("confidence", 0.0)) >= 90.0


def escalate(result: dict) -> dict:
    if should_escalate(result):
        result["escalated"] = True
        result["escalation_reason"] = "High-confidence block — requires human review"
    else:
        result["escalated"] = False
    return result
