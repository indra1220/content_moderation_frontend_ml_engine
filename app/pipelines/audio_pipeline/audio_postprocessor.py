from app.pipelines.text_pipeline.text_postprocessor import postprocess_text_result


def postprocess_audio_result(result: dict) -> dict:
    text_result = postprocess_text_result(
        result["text_moderation"],
        result.get("transcript", "")
    )
    result["text_moderation"] = text_result
    result["status"] = text_result["status"]
    result["reason"]  = text_result["reason"]
    return result
