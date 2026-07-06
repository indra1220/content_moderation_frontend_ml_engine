import tkinter as tk
from tkinter import filedialog
from app.pipelines.image_pipeline.image_moderator import moderate_image
from app.pipelines.image_pipeline.image_postprocessor import postprocess_image_result
from app.models.manager.model_manager import ModelManager
from app.reports.json_writer import write_json
from app.reports.audit_logger import log_result
from app.reports.summary_builder import build_summary
from pathlib import Path


def pick_file() -> str:
    root = tk.Tk()
    root.withdraw()
    path = filedialog.askopenfilename(
        title="Select an image file",
        filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp *.webp")]
    )
    root.destroy()
    if not path:
        raise SystemExit("No file selected.")
    return path


def run(image_path: str) -> dict:
    model_manager = ModelManager()
    result = moderate_image(image_path, model_manager)
    result = postprocess_image_result(result)
    log_result(result)
    write_json(result, f"{Path(image_path).stem}_image_result.json")
    print(build_summary(result))
    return result


if __name__ == "__main__":
    path = pick_file()
    run(path)
