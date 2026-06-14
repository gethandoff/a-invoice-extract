# Customizing this for a client

The swap-in points, in the order you'll usually touch them:

### 1. The output schema — `src/schema.py`
Change `Invoice` / `LineItem` fields to match the client's accounting system
(e.g. add `po_number`, `payment_terms`, `tax_id`). The schema is sent to the model,
so adding a field is enough for it to start extracting that field.

### 2. The model — `src/model.py`
This is the only file that names the LLM. For a paid deployment:
- Add the client's own API key (their cost becomes a transparent pass-through line item).
- Or switch providers — replace the `google.genai` block with the client's preferred model.
  Keep the same `extract_structured(...) -> dict` signature and everything else is unchanged.

### 3. The extraction prompt — `src/extract.py` (`PROMPT`)
Tune for the client's document quirks (multi-page invoices, foreign currencies,
handwritten fields, specific vendor formats).

### 4. Output destination
`src/cli.py` writes JSON/CSV. For a client you'll usually add a destination:
- Append rows to a Google Sheet (`gspread`).
- POST to their accounting API (QuickBooks, Xero).
- Drop files in a watched folder.
Add a `src/sink.py` and call it from the CLI.

### 5. Batch mode
For volume, wrap `extract_invoice` in a loop over a folder and write one combined CSV.
Add a `--batch DIR` flag to the CLI.

### Production notes
- Add retries/backoff around the model call for rate limits.
- Log low-confidence extractions for human review instead of silently trusting them.
- Never commit real client invoices — they contain PII.
