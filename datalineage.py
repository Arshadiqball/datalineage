"""datalineage — every training row points back at a source and a license."""
from __future__ import annotations


def row(source: str, start: int, end: int, license_name: str, text: str) -> dict:
    if not source.strip() or not license_name.strip() or not text.strip():
        raise ValueError("source, license, and text required")
    if end <= start or start < 0:
        raise ValueError("invalid byte range")
    return {
        "source": source.strip(),
        "start": start,
        "end": end,
        "license": license_name.strip(),
        "text": text.strip(),
    }
