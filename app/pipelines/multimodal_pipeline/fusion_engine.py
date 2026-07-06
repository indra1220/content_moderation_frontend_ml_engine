def fuse_results(results: list) -> dict:
    """
    Fuse moderation results from multiple modalities.
    Worst-case status wins: BLOCKED > FLAGGED > APPROVED.
    """
    rank = {"APPROVED": 0, "FLAGGED": 1, "BLOCKED": 2}
    final_status = "APPROVED"
    max_confidence = 0.0
    reasons = []

    for r in results:
        status = r.get("status", "APPROVED")
        if rank.get(status, 0) > rank.get(final_status, 0):
            final_status = status
        conf = float(r.get("confidence", 0.0))
        max_confidence = max(max_confidence, conf)
        if r.get("reason"):
            reasons.append(f"[{r.get('modality', 'unknown')}] {r['reason']}")

    return {
        "status": final_status,
        "confidence": round(max_confidence, 2),
        "reasons": reasons,
        "modality_results": results
    }
