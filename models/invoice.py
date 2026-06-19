"""billing-service/models/invoice.py — invoice event payload models."""
from pydantic import BaseModel
from typing import Literal


class InvoiceEvent(BaseModel):
    invoice_id: str
    customer_id: str
    amount_cents: int
    currency: str = "USD"
    event_type: Literal["invoice.created", "invoice.refunded", "invoice.paid"]


class RefundRequest(BaseModel):
    invoice_id: str
    refund_amount_cents: int
    reason: str
