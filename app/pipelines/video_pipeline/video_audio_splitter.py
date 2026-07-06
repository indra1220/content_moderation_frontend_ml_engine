from moviepy import VideoFileClip


def split_audio(video_path: str, output_audio: str) -> str:
    clip = VideoFileClip(video_path)
    try:
        if clip.audio is None:
            raise RuntimeError(f"No audio track found in: {video_path}")
        clip.audio.write_audiofile(output_audio, logger=None)
    finally:
        clip.close()
    return output_audio
