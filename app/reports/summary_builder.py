def build_summary(result: dict) -> dict:
    summary = {
        "file":       result.get("file"),
        "modality":   result.get("modality"),
        "status":     result.get("status"),
        "reason":     result.get("reason"),
        "confidence": result.get("confidence"),
    }

    # Video-specific: show both visual and audio verdicts
    if result.get("modality") == "video":
        s = result.get("summary", {})
        summary["visual_status"]  = s.get("visual_status")
        summary["audio_status"]   = s.get("audio_status")
        summary["final_status"]   = s.get("final_status")
        summary["frames_checked"] = s.get("total_frames_checked")
        summary["frames_blocked"] = s.get("frames_blocked")
        summary["frames_flagged"] = s.get("frames_flagged")
        summary["max_nsfw_score"] = s.get("max_nsfw_score")
        summary["cross_modal_inconsistency"] = result.get("cross_modal_inconsistency")
    else:
        summary["violations"] = len(
            result.get("violated_frames", result.get("violations", []))
        )

    return summary
