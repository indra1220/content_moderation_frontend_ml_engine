import soundfile as sf
import librosa
from pathlib import Path


def convert_to_wav(audio_path: str, output_path: str = "temp_audio.wav") -> str:
    """Convert any audio format to 16kHz mono WAV for Whisper using librosa."""
    y, _ = librosa.load(audio_path, sr=16000, mono=True)
    sf.write(output_path, y, 16000)
    return output_path
