"""Tiny Streamlit drop-zone UI for the invoice extractor.

    streamlit run app.py

Drag in a PDF / image / text invoice and get structured data + a CSV download.
Run locally for the demo (Streamlit isn't hosted at $0); record a GIF for the portfolio.
"""
from __future__ import annotations

import tempfile
from pathlib import Path

import streamlit as st

try:
    from dotenv import load_dotenv

    load_dotenv()
except ImportError:
    pass

from src.cli import to_csv
from src.extract import extract_invoice

st.set_page_config(page_title="Invoice Extractor", page_icon="🧾")
st.title("🧾 Invoice / Document Extractor")
st.caption("Drop an invoice → get structured JSON + CSV. Demo of a one-time client automation.")

uploaded = st.file_uploader(
    "Drop an invoice (PDF, PNG, JPG, or TXT)",
    type=["pdf", "png", "jpg", "jpeg", "txt"],
)

if uploaded:
    with st.spinner("Extracting…"):
        suffix = Path(uploaded.name).suffix
        with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
            tmp.write(uploaded.getbuffer())
            tmp_path = tmp.name
        invoice = extract_invoice(tmp_path)

    st.subheader(f"{invoice.vendor} — {invoice.invoice_number}")
    st.write(f"**Date:** {invoice.invoice_date}  |  **Total:** {invoice.total} {invoice.currency}")

    st.dataframe(
        [item.model_dump() for item in invoice.line_items],
        use_container_width=True,
    )

    col1, col2 = st.columns(2)
    col1.download_button(
        "Download JSON", invoice.model_dump_json(indent=2), "invoice.json", "application/json"
    )
    col2.download_button("Download CSV", to_csv(invoice), "invoice.csv", "text/csv")
else:
    st.info("No file yet. Try `sample_data/acme_invoice.txt` from this repo.")
