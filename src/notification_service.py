"""
notification_service.py

A multi-module notification service.
Sends notifications via email, SMS, and webhook channels.
BASELINE state: no retry, no contract tests, no coverage enforcement.
"""

import logging
import time
import requests

logger = logging.getLogger(__name__)

DEFAULT_TIMEOUT = 5


class NotificationError(Exception):
    """Raised when a notification delivery fails."""


def send_webhook(url: str, payload: dict) -> bool:
    """POST payload to a webhook URL. Returns True on success."""
    if not url or not url.startswith("http"):
        raise ValueError("url must be a non-empty http/https string")
    response = requests.post(url, json=payload, timeout=DEFAULT_TIMEOUT)
    response.raise_for_status()
    return True


def send_email(to: str, subject: str, body: str) -> dict:
    """Simulate sending an email. Returns a delivery receipt dict."""
    if not to or "@" not in to:
        raise ValueError("to must be a valid email address")
    if not subject:
        raise ValueError("subject must not be empty")
    logger.info("email op=send to=%s subject=%s", to, subject[:40])
    return {"channel": "email", "to": to, "status": "delivered"}


def send_sms(phone: str, message: str) -> dict:
    """Simulate sending an SMS. Returns a delivery receipt dict."""
    if not phone or not phone.startswith("+"):
        raise ValueError("phone must start with + (E.164 format)")
    if not message:
        raise ValueError("message must not be empty")
    logger.info("sms op=send phone=%s", phone)
    return {"channel": "sms", "phone": phone, "status": "delivered"}


def notify_all(channels: list, payload: dict) -> list:
    """Dispatch a notification through all supplied channels.

    channels: list of dicts with keys 'type' and channel-specific fields.
    Returns list of receipt dicts.
    """
    receipts = []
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
            logger.warning("unknown channel type=%s", ch_type)
    return receipts
