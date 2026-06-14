# Project A — Invoice / Document Data Extractor

> Drop in a PDF, image, or text invoice → get structured JSON/CSV out
> (vendor, date, line items, totals).

**Client hook:** *Stop hand-keying invoices into your accounting system.*

### Example (real output)

Running `python -m src.cli sample_data/verde_invoice.txt` against a messy text invoice
returns clean, validated, import-ready data:

```json
{
  "vendor": "Verde Landscaping",
  "invoice_number": "2026-117",
  "invoice_date": "2026-03-21",
  "currency": "USD",
  "line_items": [
    { "description": "Spring cleanup (labor, 6 hrs)", "quantity": 6.0, "unit_price": 45.0, "amount": 270.0 },
    { "description": "Mulch, hardwood (cu yd)",        "quantity": 8.0, "unit_price": 32.0, "amount": 256.0 },
    { "description": "Seasonal flower planting",       "quantity": 1.0, "unit_price": 180.0, "amount": 180.0 }
  ],
  "subtotal": 706.0,
  "tax": 47.66,
  "total": 753.66
}
```

> The same runs through a drag-and-drop Streamlit UI (`streamlit run app.py`), and on PDFs
> and photos of invoices — Gemini reads them with vision.

## What it does

Reads an invoice with a vision-capable LLM, validates the result against a strict
`pydantic` schema, and outputs clean JSON or CSV ready to import into accounting software.
The schema catches malformed numbers before they reach the books.

## Quick start

```bash
pip install -r requirements.txt

# Run the demo (no API key needed — uses a deterministic offline stub)
python demo.py

# Or the drag-and-drop UI
streamlit run app.py

# Or the CLI
python -m src.cli sample_data/acme_invoice.txt
python -m src.cli sample_data/verde_invoice.txt --format csv -o out.csv
```

### Enable real extraction (any invoice)

```bash
cp .env.example .env
# add a free Gemini key from https://aistudio.google.com/apikey
python demo.py        # now reads the file for real (PDF / image / text)
```

## How it works

```
invoice file ──▶ src/extract.py ──▶ src/model.py (LLM wrapper) ──▶ pydantic Invoice ──▶ JSON/CSV
```

- **`src/model.py`** is the *only* place the LLM provider is named. Swap Gemini for
  Claude/OpenAI here and nothing else changes. With no `GEMINI_API_KEY`, it returns a
  deterministic stub so the demo and tests run offline.
- **`src/schema.py`** defines the output shape — edit it to match a client's fields.

## Tests

```bash
pytest
```

The test suite proves the success criterion (line items extracted, `subtotal + tax == total`)
and runs in CI without an API key.

## Customize for a client

See [CUSTOMIZE.md](CUSTOMIZE.md).

## License

MIT
