# billing-service

Receives invoice and refund events from upstream services via signed webhooks.

## Architecture

```
upstream  ──[signs JWT]──>  POST /api/v1/billing/webhook  ──> billing-service
                                  (HS256 shared secret)
```

Every webhook carries an `Authorization: Bearer <jwt>` header. The JWT is
signed by the upstream service with a shared symmetric secret (HS256).

## Open issues

- **BILL-073** — ~3% of webhook receipts return 401 with `InvalidSignatureError`.
  Replaying the same token a few seconds later succeeds. Root cause unconfirmed.

## Layout

- `api/` — webhook handlers
- `core/` — business logic (validators, event dispatch, persistence helpers)
- `models/` — pydantic event payload models
- `config/` — service configuration
