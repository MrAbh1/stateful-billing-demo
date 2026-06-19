"""billing-service/api/webhook_handler.py — invoice event webhook receiver.

Receives invoice.created / invoice.refunded events.
Each webhook is JWT-signed with the shared HS256 secret.
"""
from fastapi import APIRouter, Header, HTTPException
from billing_service.core.jwt_utils import verify_webhook_token
from billing_service.models.invoice import InvoiceEvent

router = APIRouter()


@router.post("/api/v1/billing/webhook")
async def receive_invoice_event(
    event: InvoiceEvent,
    authorization: str = Header(...),
):
    token = authorization.removeprefix("Bearer ").strip()

    try:
        payload = verify_webhook_token(token)
    except Exception as exc:
        raise HTTPException(401, f"webhook auth failed: {exc}")

    if payload.get("aud") != "billing-service":
        raise HTTPException(403, "wrong audience")

    return {"received": event.invoice_id, "issuer": payload.get("iss")}
