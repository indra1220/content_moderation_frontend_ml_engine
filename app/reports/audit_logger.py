import logging
from datetime import datetime

logging.basicConfig(
    filename="audit.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)


def log_result(result: dict) -> None:
    logging.info(
        f"file={result.get('file')} | modality={result.get('modality')} | "
        f"status={result.get('status')} | confidence={result.get('confidence')} | "
        f"reason={result.get('reason')}"
    )
