def check_consistency(fused: dict, validation: dict) -> dict:
    fused["cross_modal_inconsistency"] = validation["inconsistent"]
    if validation["inconsistent"] and fused["status"] == "APPROVED":
        fused["status"] = "FLAGGED"
        fused["reasons"].append("Cross-modal inconsistency detected — manual review recommended")
    elif validation["inconsistent"]:
        fused["reasons"].append("Cross-modal inconsistency detected — manual review recommended")
    return fused
