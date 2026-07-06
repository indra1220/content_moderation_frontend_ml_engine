from app.pipelines.text_pipeline.text_moderator import moderate_text
from app.pipelines.text_pipeline.text_postprocessor import postprocess_text_result
from app.reports.json_writer import write_json
from app.reports.audit_logger import log_result
from app.reports.summary_builder import build_summary


def run(text: str) -> dict:
    result = moderate_text(text)
    result = postprocess_text_result(result, text)
    result["modality"] = "text"
    result["file"] = "text_input"
    log_result(result)
    write_json(result, "text_result.json")
    print(build_summary(result))
    return result


if __name__ == "__main__":
    sample = input("Enter text to moderate: ").strip()
    run(sample)
