import tkinter as tk
from tkinter import filedialog
from app.pipelines.video_pipeline.video_aggregator import moderate_video
from app.pipelines.video_pipeline.video_postprocessor import postprocess_video_result
from app.models.manager.model_manager import ModelManager
from app.reports.json_writer import write_json
from app.reports.audit_logger import log_result
from app.reports.summary_builder import build_summary
from pathlib import Path


def pick_file() -> str:
    root = tk.Tk()
    root.withdraw()
    path = filedialog.askopenfilename(
        title="Select a video file",
        filetypes=[("Video files", "*.mp4 *.avi *.mov *.mkv *.webm")]
    )
    root.destroy()
    if not path:
        raise SystemExit("No file selected.")
    return path


def run(video_path: str) -> dict:
    model_manager = ModelManager()
    result = moderate_video(video_path, model_manager)
    result = postprocess_video_result(result)
    log_result(result)
    write_json(result, f"{Path(video_path).stem}_video_result.json")
    print(build_summary(result))
    return result


if __name__ == "__main__":
    path = pick_file()
    run(path)
