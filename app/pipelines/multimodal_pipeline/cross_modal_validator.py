def validate_cross_modal(results: list) -> dict:
    """
    Check if multiple modalities agree on the verdict.
    Flags inconsistency if one modality blocks while another approves.
    """
    statuses = [r.get("status", "APPROVED") for r in results]
    has_block   = "BLOCKED" in statuses
    has_approved = "APPROVED" in statuses
    inconsistent = has_block and has_approved

    return {
        "inconsistent": inconsistent,
        "statuses": statuses
    }
