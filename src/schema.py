"""Invoice schema. Edit these fields to match a client's accounting system."""
from __future__ import annotations

from pydantic import BaseModel, Field


class LineItem(BaseModel):
    description: str = Field(description="Description of the line item")
    quantity: float = Field(description="Quantity ordered")
    unit_price: float = Field(description="Price per unit")
    amount: float = Field(description="Line total (quantity * unit_price)")


class Invoice(BaseModel):
    vendor: str = Field(description="Vendor / supplier name")
    invoice_number: str = Field(description="Invoice number or ID")
    invoice_date: str = Field(description="Invoice date in ISO format YYYY-MM-DD")
    currency: str = Field(default="USD", description="ISO currency code, e.g. USD")
    line_items: list[LineItem] = Field(description="All line items on the invoice")
    subtotal: float = Field(description="Sum of line items before tax")
    tax: float = Field(default=0.0, description="Tax amount")
    total: float = Field(description="Grand total including tax")
