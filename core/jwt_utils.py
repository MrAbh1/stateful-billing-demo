"""billing-service/core/jwt_utils.py — local JWT validation utility.

Verifies that incoming webhook tokens were signed with the shared HS256 secret.
"""
import os
import jwt  # pyjwt 2.x

BILLING_JWT_SECRET = os.environ["BILLING_WEBHOOK_SECRET"]
BILLING_JWT_ISSUER = "https://auth.acme.io"
BILLING_JWT_AUDIENCE = "billing-service"


def verify_webhook_token(token: str) -> dict:
    """Verify a JWT signed with the shared webhook secret. Raises on failure."""
    return jwt.decode(
        token,
        BILLING_JWT_SECRET,
        algorithms=["HS256"],
        issuer=BILLING_JWT_ISSUER,
        audience=BILLING_JWT_AUDIENCE,
    )
