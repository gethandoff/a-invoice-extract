"""Proves the success criterion: the sample invoice extracts to the expected totals.

Runs with no API key (uses the deterministic offline stub), so it works in CI.
"""
from pathlib import Path

from src.extract import extract_invoice
from src.schema import Invoice

SAMPLE = Path(__file__).parent.parent / "sample_data" / "acme_invoice.txt"


def test_extracts_valid_invoice():
    invoice = extract_invoice(SAMPLE)
    assert isinstance(invoice, Invoice)


def test_line_items_present():
    invoice = extract_invoice(SAMPLE)
    assert len(invoice.line_items) == 3
    assert invoice.line_items[0].description.startswith("Printer paper")


def test_totals_are_consistent():
    """Success criterion: subtotal + tax == total, and totals match the document."""
    invoice = extract_invoice(SAMPLE)
    assert invoice.subtotal == 203.50
    assert invoice.tax == 14.25
    assert invoice.total == 217.75
    assert round(invoice.subtotal + invoice.tax, 2) == invoice.total
