"""One-command demo: extract the sample invoice and print JSON + CSV.

    python demo.py

Works with no API key (uses a deterministic offline stub) or with a real
GEMINI_API_KEY in your environment / .env file.
"""
from __future__ import annotations

import os
from pathlib import Path

# Load .env if python-dotenv is installed (optional convenience).
try:
    from dotenv import load_dotenv

    load_dotenv()
except ImportError:
    pass

from src.cli import to_csv
from src.extract import extract_invoice

SAMPLE = Path(__file__).parent / "sample_data" / "acme_invoice.txt"


def main() -> None:
    mode = "LIVE (Gemini API)" if os.environ.get("GEMINI_API_KEY") else "OFFLINE stub (no API key set)"
    print(f"=== Invoice Extractor demo — {mode} ===\n")
    print(f"Reading: {SAMPLE.name}\n")

    invoice = extract_invoice(SAMPLE)

    print("--- Structured JSON ---")
    print(invoice.model_dump_json(indent=2))
    print("\n--- CSV ---")
    print(to_csv(invoice))
    print(f"Extracted {len(invoice.line_items)} line items. Total: {invoice.total} {invoice.currency}")


if __name__ == "__main__":
    main()
