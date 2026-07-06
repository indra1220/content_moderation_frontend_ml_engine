import os
import tempfile
from pathlib import Path

from app.pipelines.video_pipeline.frame_extractor import extract_frames
from app.pipelines.video_pipeline.video_moderator import moderate_video_frames
from app.pipelines.video_pipeline.video_audio_splitter import split_audio
from app.pipelines.audio_pipeline.audio_moderator import moderate_audio


# Status severity rank — higher = worse
_RANK = {"APPROVED": 0, "FLAGGED": 1, "BLOCKED": 2}


def _worst(a: str, b: str) -> str:
    return a if _RANK.get(a, 0) >= _RANK.get(b, 0) else b


def moderate_video(video_path: str, model_manager) -> dict:
    video_name = Path(video_path).name.strip()

    # ── Step 1: Frame extraction + visual moderation ─────────────────────────
    print(f"\n[VIDEO] Extracting frames from: {video_path}")
    frames_folder, metadata = extract_frames(video_path)

    print(f"[VIDEO] Moderating {metadata['frames_extracted']} frames...")
    frame_data = moderate_video_frames(frames_folder, metadata, model_manager)
    frame_summary = frame_data["summary"]

    if frame_summary["blocked"] >= 1:
        visual_status = "BLOCKED"
        visual_reason = "Unsafe visual content — one or more frames blocked"
    elif frame_summary["flagged"] >= 1:
        visual_status = "FLAGGED"
        visual_reason = "Suspicious visual content — one or more frames flagged"
    else:
        visual_status = "APPROVED"
        visual_reason = "No unsafe visual content detected"

    # ── Step 2: Auto-extract audio + audio moderation ────────────────────────
    audio_result = None
    audio_status = "APPROVED"
    audio_reason = "No audio track found or audio moderation skipped"

    tmp = tempfile.NamedTemporaryFile(suffix=".wav", delete=False)
    tmp_path = tmp.name
    tmp.close()

    try:
        print(f"[AUDIO] Extracting audio from video...")
        split_audio(video_path, tmp_path)

        print(f"[AUDIO] Running audio moderation...")
        audio_result = moderate_audio(tmp_path)
        audio_status = audio_result["status"]
        audio_reason = audio_result["reason"]
        print(f"[AUDIO] Status: {audio_status} — {audio_reason}")

    except RuntimeError as e:
        # No audio track in video — not a failure
        audio_reason = str(e)
        print(f"[AUDIO] Skipped: {e}")
    except Exception as e:
        audio_status = "FLAGGED"
        audio_reason = f"Audio moderation error: {e}"
        print(f"[AUDIO] Error: {e}")
    finally:
        if os.path.exists(tmp_path):
            os.remove(tmp_path)

    # ── Step 3: 2-step cross-verification ────────────────────────────────────
    # Rule: if EITHER visual OR audio is unsafe → final is worst of both
    # If both agree → straightforward
    # If they disagree → flag inconsistency and take worst-case
    final_status = _worst(visual_status, audio_status)

    visual_rank = _RANK.get(visual_status, 0)
    audio_rank  = _RANK.get(audio_status, 0)
    inconsistent = visual_rank != audio_rank

    if final_status == "BLOCKED":
        final_reason = "Content BLOCKED — unsafe signal detected"
        if visual_status == "BLOCKED" and audio_status == "BLOCKED":
            final_reason = "Content BLOCKED — both visual frames and audio are unsafe"
        elif visual_status == "BLOCKED":
            final_reason = "Content BLOCKED — unsafe visual frames detected"
        elif audio_status == "BLOCKED":
            final_reason = "Content BLOCKED — unsafe audio/transcript detected"
    elif final_status == "FLAGGED":
        final_reason = "Content FLAGGED — suspicious signal detected"
        if inconsistent:
            final_reason = "Content FLAGGED — cross-modal inconsistency (visual vs audio mismatch)"
    else:
        final_reason = "Content APPROVED — both visual and audio passed moderation"

    return {
        "file":     video_name,
        "modality": "video",
        "status":   final_status,
        "reason":   final_reason,
        "cross_modal_inconsistency": inconsistent,
        "visual_moderation": {
            "status":  visual_status,
            "reason":  visual_reason,
            "summary": frame_summary,
            "violated_frames": frame_data["violated_frames"]
        },
        "audio_moderation": {
            "status":     audio_status,
            "reason":     audio_reason,
            "transcript": audio_result.get("transcript", "") if audio_result else "",
            "audio_events": audio_result.get("audio_events", {}) if audio_result else {},
            "text_moderation": audio_result.get("text_moderation", {}) if audio_result else {}
        },
        "metadata": metadata,
        "summary": {
            "total_frames_checked": frame_summary["total_frames_checked"],
            "frames_blocked":       frame_summary["blocked"],
            "frames_flagged":       frame_summary["flagged"],
            "frames_approved":      frame_summary["approved"],
            "max_nsfw_score":       frame_summary["max_nsfw_score"],
            "audio_status":         audio_status,
            "visual_status":        visual_status,
            "final_status":         final_status
        },
        "all_frame_results": frame_data["all_frame_results"]
    }
