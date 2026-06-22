"""Baseline tests — happy path only."""
from unittest.mock import patch, MagicMock
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
import pytest
from notification_service import send_email, send_sms, send_webhook, notify_all


def test_send_email_returns_receipt():
    r = send_email("alice@example.com", "Hello", "Body text")
    assert r["channel"] == "email"
    assert r["status"] == "delivered"


def test_send_sms_returns_receipt():
    r = send_sms("+1234567890", "Test message")
    assert r["channel"] == "sms"
    assert r["status"] == "delivered"


def test_send_webhook_success():
    mock_resp = MagicMock()
    mock_resp.raise_for_status.return_value = None
    with patch("notification_service.requests.post", return_value=mock_resp):
        result = send_webhook("https://hook.example.com/notify", {"event": "test"})
    assert result is True


def test_notify_all_returns_all_receipts():
    channels = [
        {"type": "email", "to": "bob@example.com", "subject": "Hi", "body": "Hey"},
        {"type": "sms", "phone": "+9876543210", "message": "Hi"},
    ]
    receipts = notify_all(channels, {})
    assert len(receipts) == 2
    assert all(r["status"] == "delivered" for r in receipts)
