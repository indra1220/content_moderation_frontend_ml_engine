def postprocess_video_result(result: dict) -> dict:
    result["violated_count"] = len(result.get("violated_frames", []))
    return result
