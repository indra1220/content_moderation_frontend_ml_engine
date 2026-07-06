import json
import os
from pathlib import Path
from app.config import OUTPUT_DIR


def write_json(result: dict, filename: str) -> str:
    output_path = OUTPUT_DIR / filename
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=4)
    print(f"Result saved: {output_path}")
    return str(output_path)
