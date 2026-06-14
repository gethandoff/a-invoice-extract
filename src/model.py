"""Thin model wrapper — the ONLY place the LLM provider is named.

For the $0 demo this calls the Gemini free tier. For a paid client deployment,
swap the provider/model here (one place) and the rest of the codebase is unchanged.

Set GEMINI_API_KEY in your environment (see .env.example). If no key is present,
the wrapper falls back to a deterministic offline stub so the test suite and the
`--demo` flow still run without network access or a key.
"""
from __future__ import annotations

import json
import os
from typing import Any

DEFAULT_MODEL = os.environ.get("GEMINI_MODEL", "gemini-2.5-flash")


def _has_key() -> bool:
    return bool(os.environ.get("GEMINI_API_KEY"))


def extract_structured(
    *,
    prompt: str,
    file_bytes: bytes,
    mime_type: str,
    response_schema: dict[str, Any],
) -> dict[str, Any]:
    """Send a document (image/PDF) + prompt to the model and return parsed JSON.

    `response_schema` is a JSON-schema dict (from pydantic's model_json_schema()).
    Returns a plain dict matching that schema.
    """
    if not _has_key():
        return _offline_stub()

    # Imported lazily so the package installs/tests without the SDK present.
    from google import genai
    from google.genai import types

    client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
    response = client.models.generate_content(
        model=DEFAULT_MODEL,
        contents=[
            types.Part.from_bytes(data=file_bytes, mime_type=mime_type),
            prompt,
        ],
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=response_schema,
            temperature=0,
        ),
    )
    return json.loads(response.text)


def _offline_stub() -> dict[str, Any]:
    """Deterministic fixture used when no API key is configured.

    Mirrors sample_data/acme_invoice.txt so the demo and tests are reproducible.
    """
    return {
        "vendor": "Acme Office Supplies",
        "invoice_number": "INV-2026-0042",
        "invoice_date": "2026-05-14",
        "currency": "USD",
        "line_items": [
            {"description": "Printer paper, A4 (case)", "quantity": 4, "unit_price": 32.50, "amount": 130.00},
            {"description": "Ballpoint pens (box of 50)", "quantity": 3, "unit_price": 12.00, "amount": 36.00},
            {"description": "Stapler, heavy duty", "quantity": 2, "unit_price": 18.75, "amount": 37.50},
        ],
        "subtotal": 203.50,
        "tax": 14.25,
        "total": 217.75,
    }
