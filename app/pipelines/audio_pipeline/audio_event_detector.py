import librosa
import numpy as np


LOUD_THRESHOLD_DB = -10.0
SILENCE_THRESHOLD_DB = -60.0


def detect_audio_events(audio_path: str) -> dict:
    try:
        y, sr = librosa.load(audio_path, sr=None, mono=True)
        rms = librosa.feature.rms(y=y)[0]
        db  = librosa.amplitude_to_db(rms, ref=np.max)

        mean_db   = float(np.mean(db))
        is_loud   = mean_db >= LOUD_THRESHOLD_DB
        is_silent = mean_db <= SILENCE_THRESHOLD_DB

        return {
            "mean_db": round(mean_db, 2),
            "is_loud": is_loud,
            "is_silent": is_silent
        }
    except Exception as e:
        return {"mean_db": 0.0, "is_loud": False, "is_silent": False, "error": str(e)}
