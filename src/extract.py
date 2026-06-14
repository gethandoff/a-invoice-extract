"""Core extraction: a document file -> validated Invoice."""
from __future__ import annotations

import mimetypes
from pathlib import Path

from .model import extract_structured
from .schema import Invoice

PROMPT = (
    "Extract the invoice data from this document. Return every line item with its "
    "description, quantity, unit price, and line amount. Use ISO date format "
    "(YYYY-MM-DD). If a field is missing, use a sensible default (0 for amounts, "
    "empty string for text). Do not invent values that aren't present."
)


def guess_mime(path: Path) -> str:
    mime, _ = mimetypes.guess_type(str(path))
    if mime:
        return mime
    # Fallbacks for the formats we care about.
    return {".pdf": "application/pdf", ".png": "image/png", ".jpg": "image/jpeg"}.get(
        path.suffix.lower(), "application/octet-stream"
    )


def extract_invoice(path: str | Path) -> Invoice:
    """Read an invoice file (PDF or image) and return a validated Invoice."""
    path = Path(path)
    data = extract_structured(
        prompt=PROMPT,
        file_bytes=path.read_bytes(),
        mime_type=guess_mime(path),
        response_schema=Invoice.model_json_schema(),
    )
    return Invoice.model_validate(data)
