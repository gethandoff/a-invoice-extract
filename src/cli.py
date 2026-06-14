"""Command-line interface: extract an invoice to JSON or CSV.

    python -m src.cli sample_data/acme_invoice.pdf
    python -m src.cli sample_data/acme_invoice.pdf --format csv -o out.csv
"""
from __future__ import annotations

import argparse
import csv
import io
import sys

# Load .env for CLI use so a configured GEMINI_API_KEY is picked up. (model.py and
# the test suite deliberately do NOT load .env, keeping tests hermetic/offline.)
try:
    from dotenv import load_dotenv

    load_dotenv()
except ImportError:
    pass

from .extract import extract_invoice
from .schema import Invoice


def to_csv(invoice: Invoice) -> str:
    buf = io.StringIO()
    writer = csv.writer(buf)
    writer.writerow(["vendor", "invoice_number", "invoice_date", "currency",
                     "description", "quantity", "unit_price", "amount"])
    for item in invoice.line_items:
        writer.writerow([
            invoice.vendor, invoice.invoice_number, invoice.invoice_date, invoice.currency,
            item.description, item.quantity, item.unit_price, item.amount,
        ])
    writer.writerow([])
    writer.writerow(["", "", "", "", "subtotal", "", "", invoice.subtotal])
    writer.writerow(["", "", "", "", "tax", "", "", invoice.tax])
    writer.writerow(["", "", "", "", "total", "", "", invoice.total])
    return buf.getvalue()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Extract structured data from an invoice.")
    parser.add_argument("file", help="Path to a PDF or image invoice")
    parser.add_argument("--format", choices=["json", "csv"], default="json")
    parser.add_argument("-o", "--output", help="Write to a file instead of stdout")
    args = parser.parse_args(argv)

    invoice = extract_invoice(args.file)
    out = invoice.model_dump_json(indent=2) if args.format == "json" else to_csv(invoice)

    if args.output:
        with open(args.output, "w", newline="", encoding="utf-8") as f:
            f.write(out)
        print(f"Wrote {args.format.upper()} to {args.output}", file=sys.stderr)
    else:
        print(out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
