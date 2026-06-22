"""Baseline tests — happy path only."""
from unittest.mock import patch, MagicMock
import pytest
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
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


# ---------------------------------------------------------------------------
# Validation branch tests added in Ex3 (cover previously-missing lines)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("to,subject", [("bad", "Hi"), ("a@b.com", "")])
def test_send_email_invalid_raises(to, subject):
    with pytest.raises(ValueError):
        send_email(to, subject, "body")


@pytest.mark.parametrize("phone,msg", [("12345", "Hi"), ("+1", "")])
def test_send_sms_invalid_raises(phone, msg):
    with pytest.raises(ValueError):
        send_sms(phone, msg)


def test_send_webhook_invalid_url_raises():
    with pytest.raises(ValueError):
        send_webhook("ftp://bad", {})


def test_notify_all_webhook_channel():
    mock_resp = MagicMock()
    mock_resp.raise_for_status.return_value = None
    channels = [{"type": "webhook", "url": "https://hook.example.com/n"}]
    with patch("notification_service.requests.post", return_value=mock_resp):
        receipts = notify_all(channels, {"event": "test"})
    assert receipts[0]["status"] == "delivered"


def test_notify_all_unknown_channel_skipped():
    receipts = notify_all([{"type": "fax", "number": "555"}], {})
    assert receipts == []


# ---------------------------------------------------------------------------
# Feature flag tests added in Ex13
# ---------------------------------------------------------------------------

def test_dry_run_flag_off_delivers():
    """When NOTIFY_DRY_RUN=0 (default), status is 'delivered'."""
    import notification_service as ns
    original = ns._DRY_RUN
    ns._DRY_RUN = False
    try:
        r = send_email("a@b.com", "S", "B")
        assert r["status"] == "delivered"
    finally:
        ns._DRY_RUN = original


def test_dry_run_flag_on_skips_delivery():
    """When NOTIFY_DRY_RUN=1, status is 'dry_run' and no real send occurs."""
    import notification_service as ns
    original = ns._DRY_RUN
    ns._DRY_RUN = True
    try:
        r = send_email("a@b.com", "S", "B")
        assert r["status"] == "dry_run"
    finally:
        ns._DRY_RUN = original
