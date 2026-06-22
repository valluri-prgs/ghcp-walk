"""
notification_service.py

A multi-module notification service.
Sends notifications via email, SMS, and webhook channels.
BASELINE state: no retry, no contract tests, no coverage enforcement.
"""

import logging
import os
import time
import requests

from resilience import with_retry, RetryError

logger = logging.getLogger(__name__)

DEFAULT_TIMEOUT = 5

# Feature flag: set NOTIFY_DRY_RUN=1 to log but not actually deliver.
# Default OFF. Lifecycle: enable for testing, disable for production.
_DRY_RUN = os.environ.get("NOTIFY_DRY_RUN", "0") == "1"


# ---------------------------------------------------------------------------
# Validation helpers (extracted in Ex3 — behavior unchanged)
# ---------------------------------------------------------------------------

def _validate_email(to: str, subject: str) -> None:
    if not to or "@" not in to:
        raise ValueError("to must be a valid email address")
    if not subject:
        raise ValueError("subject must not be empty")


def _validate_sms(phone: str, message: str) -> None:
    if not phone or not phone.startswith("+"):
        raise ValueError("phone must start with + (E.164 format)")
    if not message:
        raise ValueError("message must not be empty")


def _validate_webhook(url: str) -> None:
    if not url or not url.startswith("http"):
        raise ValueError("url must be a non-empty http/https string")


class NotificationError(Exception):
    """Raised when a notification delivery fails."""


def send_webhook(url: str, payload: dict) -> bool:
    """POST payload to a webhook URL. Retries up to 3 times with backoff."""
    _validate_webhook(url)
    def _post():
        response = requests.post(url, json=payload, timeout=DEFAULT_TIMEOUT)
        response.raise_for_status()
        return True
    try:
        return with_retry(_post, retry_on=(requests.exceptions.RequestException,))
    except RetryError as exc:
        raise NotificationError(f"Webhook delivery failed after retries: {url}") from exc


def send_email(to: str, subject: str, body: str) -> dict:
    """Simulate sending an email. Returns a delivery receipt dict."""
    _validate_email(to, subject)
    if _DRY_RUN:
        logger.info("email op=dry_run to=%s subject=%s", to, subject[:40])
        return {"channel": "email", "to": to, "status": "dry_run"}
    logger.info("email op=send to=%s subject=%s", to, subject[:40])
    return {"channel": "email", "to": to, "status": "delivered"}


def send_sms(phone: str, message: str) -> dict:
    """Simulate sending an SMS. Returns a delivery receipt dict."""
    _validate_sms(phone, message)
    if _DRY_RUN:
        logger.info("sms op=dry_run phone=%s", phone)
        return {"channel": "sms", "phone": phone, "status": "dry_run"}
    logger.info("sms op=send phone=%s", phone)
    return {"channel": "sms", "phone": phone, "status": "delivered"}


def notify_all(channels: list, payload: dict) -> list:
    """Dispatch a notification through all supplied channels.

    channels: list of dicts with keys 'type' and channel-specific fields.
    Returns list of receipt dicts.
    """
    receipts = []
    t0 = time.monotonic()
    logger.info("notify_all op=start channel_count=%d", len(channels))
    for ch in channels:
        ch_type = ch.get("type")
        if ch_type == "email":
            receipts.append(send_email(ch["to"], ch["subject"], ch["body"]))
        elif ch_type == "sms":
            receipts.append(send_sms(ch["phone"], ch["message"]))
        elif ch_type == "webhook":
            receipts.append({"channel": "webhook", "url": ch["url"],
                              "status": "delivered" if send_webhook(ch["url"], payload) else "failed"})
        else:
            logger.warning("notify_all op=skip unknown_channel_type=%s", ch_type)
    elapsed_ms = (time.monotonic() - t0) * 1000
    logger.info("notify_all op=complete delivered=%d elapsed_ms=%.2f", len(receipts), elapsed_ms)
    return receipts
