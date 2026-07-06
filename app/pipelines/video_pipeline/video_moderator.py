import os
import cv2
from pathlib import Path
from PIL import Image

from app.pipelines.image_pipeline.image_moderator import moderate_image
from app.pipelines.image_pipeline.image_postprocessor import postprocess_image_result
from app.config import VIDEO_CONFIG


def moderate_video_frames(frames_folder: str, metadata: dict, model_manager) -> dict:
    frame_paths = sorted(
        [os.path.join(frames_folder, f)
         for f in os.listdir(frames_folder) if f.lower().endswith(".jpg")]
    )

    fps              = metadata.get("fps", 1.0)
    resize_w         = VIDEO_CONFIG.get("resize_width", 224)
    resize_h         = VIDEO_CONFIG.get("resize_height", 224)
    early_exit_limit = VIDEO_CONFIG.get("early_exit_blocked", 3)

    violated    = []
    all_results = []
    blocked = flagged = approved = 0
    max_nsfw    = 0.0
    early_exit  = False

    for frame_path in frame_paths:
        frame_name  = Path(frame_path).stem
        frame_index = int(frame_name.split("_")[-1]) if "_" in frame_name else 0
        timestamp   = round(frame_index / max(fps, 1.0), 4)

        try:
            bgr = cv2.imread(frame_path)
            if bgr is None:
                continue
            rgb    = cv2.cvtColor(cv2.resize(bgr, (resize_w, resize_h)), cv2.COLOR_BGR2RGB)
            result = moderate_image(Image.fromarray(rgb), model_manager, file_name=frame_name)
            result = postprocess_image_result(result)
            result["frame_index"] = frame_index
            result["timestamp"]   = timestamp

            nsfw_val = result.get("scores", {}).get("nsfw", 0.0)
            max_nsfw = max(max_nsfw, float(nsfw_val))

            if result["status"] == "BLOCKED":
                blocked += 1
                violated.append(result)
                all_results.append(result)
                if blocked >= early_exit_limit:
                    early_exit = True
                    break
            elif result["status"] == "FLAGGED":
                flagged += 1
                violated.append(result)
                all_results.append(result)
            else:
                approved += 1
                all_results.append(result)

        except Exception as e:
            blocked += 1
            err = {
                "file": frame_name, "frame_index": frame_index,
                "timestamp": timestamp, "status": "BLOCKED",
                "reason": f"Inference error: {e}",
                "confidence": 0.0, "scores": {"nsfw": 0.0},
            }
            violated.append(err)
            all_results.append(err)

    return {
        "violated_frames":  violated,
        "all_frame_results": all_results,
        "early_exit":       early_exit,
        "summary": {
            "total_frames_checked": len(all_results),
            "blocked":              blocked,
            "flagged":              flagged,
            "approved":             approved,
            "max_nsfw_score":       round(max_nsfw, 2),
        },
    }
