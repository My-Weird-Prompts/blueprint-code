# BP-4.1 — The My Weird Prompts Blueprint
# Chapter 4
#
# Excerpted from: modal_app/stages/web_endpoints.py
# System snapshot: 2026-08-10
#
# This is the excerpt exactly as printed in the book, reformatted to fit
# a 76-column measure. Elisions are marked '...'. It is not the complete
# file, and it is not runnable on its own.

def _validate_webhook_secret(request, env_var: str = "WEBHOOK_SECRET"):
    """Validate X-Webhook-Secret header against given env var.
    Raises HTTPException on failure."""
    from fastapi import HTTPException

    secret = os.environ.get(env_var, "")
    if not secret:
        raise HTTPException(status_code=500,
                            detail=f"{env_var} not configured.")

    request_secret = request.headers.get("X-Webhook-Secret", "")
    if not hmac.compare_digest(request_secret, secret):
        raise HTTPException(status_code=401,
                            detail="Invalid webhook secret")


async def _parse_body(request, *, allow_empty: bool = False) -> dict:
    """Validate webhook secret + parse JSON body. Returns dict
    (possibly empty).

    If allow_empty=True, malformed/missing JSON yields {} instead of 400.
    """
    from fastapi import HTTPException

    _validate_webhook_secret(request)
    # ...
