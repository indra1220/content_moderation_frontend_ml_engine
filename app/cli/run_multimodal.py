import tkinter as tk
from tkinter import filedialog
from pathlib import Path
from app.router import route_request
from app.models.manager.model_manager import ModelManager
from app.pipelines.text_pipeline.text_moderator import moderate_text
from app.pipelines.text_pipeline.text_postprocessor import postprocess_text_result
from app.pipelines.image_pipeline.image_moderator import moderate_image
from app.pipelines.image_pipeline.image_postprocessor import postprocess_image_result
from app.pipelines.video_pipeline.video_aggregator import moderate_video
from app.pipelines.video_pipeline.video_postprocessor import postprocess_video_result
from app.pipelines.audio_pipeline.audio_moderator import moderate_audio
from app.pipelines.audio_pipeline.audio_postprocessor import postprocess_audio_result
from app.pipelines.multimodal_pipeline.final_decision_builder import build_final_decision
from app.reports.json_writer import write_json
from app.reports.audit_logger import log_result
from app.reports.summary_builder import build_summary


def pick_files() -> list:
    root = tk.Tk()
    root.withdraw()
    paths = filedialog.askopenfilenames(title="Select files for multimodal moderation")
    root.destroy()
    if not paths:
        raise SystemExit("No files selected.")
    return list(paths)


def run(file_paths: list) -> dict:
    model_manager = ModelManager()
    results = []

    for file_path in file_paths:
        modality = route_request(file_path)
        stem = Path(file_path).stem

        if modality == "text":
            text = open(file_path, encoding="utf-8").read()
            r = postprocess_text_result(moderate_text(text), text)
            r["modality"] = "text"
            r["file"] = Path(file_path).name
        elif modality == "image":
            r = postprocess_image_result(moderate_image(file_path, model_manager))
        elif modality == "video":
            r = postprocess_video_result(moderate_video(file_path, model_manager))
        elif modality == "audio":
            r = postprocess_audio_result(moderate_audio(file_path))
            r["modality"] = "audio"
            r["file"] = Path(file_path).name
        else:
            continue

        results.append(r)

    final = build_final_decision(results)
    log_result(final)
    write_json(final, "multimodal_result.json")
    print(build_summary(final))
    return final


if __name__ == "__main__":
    paths = pick_files()
    run(paths)
