import tempfile
import os


def create_temp_file(suffix: str = ".tmp") -> str:
    fd, path = tempfile.mkstemp(suffix=suffix)
    os.close(fd)
    return path


def delete_temp_file(path: str) -> None:
    if os.path.exists(path):
        os.remove(path)
