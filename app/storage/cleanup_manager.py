import os
import shutil


def cleanup_folder(folder: str) -> None:
    if os.path.exists(folder):
        shutil.rmtree(folder)
        print(f"Cleaned up: {folder}")


def cleanup_file(path: str) -> None:
    if os.path.exists(path):
        os.remove(path)
