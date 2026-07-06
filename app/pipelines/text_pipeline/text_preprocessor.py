import re


def clean_text(text: str) -> str:
    text = re.sub(r"[^\w\s',\.?!-]", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def normalize_text(text: str) -> str:
    return clean_text(text.lower())
