import tempfile
import os
from app.pipelines.audio_pipeline.audio_loader import load_audio
from app.pipelines.audio_pipeline.audio_preprocessor import convert_to_wav
from app.pipelines.audio_pipeline.speech_to_text import WhisperTranscriber
from app.pipelines.audio_pipeline.audio_event_detector import detect_audio_events
from app.pipelines.text_pipeline.text_moderator import moderate_text

_transcriber = WhisperTranscriber()


def moderate_audio(audio_path: str) -> dict:
    load_audio(audio_path)

    tmp = tempfile.NamedTemporaryFile(suffix=".wav", delete=False)
    tmp_path = tmp.name
    tmp.close()

    try:
        convert_to_wav(audio_path, tmp_path)
        transcript = _transcriber.transcribe(tmp_path)
        events     = detect_audio_events(tmp_path)
    finally:
        if os.path.exists(tmp_path):
            os.remove(tmp_path)

    text_result = moderate_text(transcript)

    return {
        "transcript":      transcript,
        "text_moderation": text_result,
        "audio_events":    events,
        "status":          text_result["status"],
        "reason":          text_result["reason"],
        "confidence":      text_result["confidence"]
    }
