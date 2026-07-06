import tkinter as tk
from tkinter import filedialog
from app.pipelines.audio_pipeline.audio_moderator import moderate_audio
from app.pipelines.audio_pipeline.audio_postprocessor import postprocess_audio_result
from app.reports.json_writer import write_json
from app.reports.audit_logger import log_result
from app.reports.summary_builder import build_summary
from pathlib import Path


def pick_file() -> str:
    root = tk.Tk()
    root.withdraw()
    path = filedialog.askopenfilename(
        title="Select an audio file",
        filetypes=[("Audio files", "*.wav *.mp3 *.flac *.m4a *.ogg")]
    )
    root.destroy()
    if not path:
        raise SystemExit("No file selected.")
    return path


def run(audio_path: str) -> dict:
    result = moderate_audio(audio_path)
    result = postprocess_audio_result(result)
    result["modality"] = "audio"
    result["file"] = Path(audio_path).name
    log_result(result)
    write_json(result, f"{Path(audio_path).stem}_audio_result.json")
    print(build_summary(result))
    return result


if __name__ == "__main__":
    path = pick_file()
    run(path)
