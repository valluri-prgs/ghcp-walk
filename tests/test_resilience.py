"""Tests for resilience.py retry helper."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
import pytest
from unittest.mock import patch
from resilience import with_retry, RetryError
from notification_service import send_webhook, NotificationError


# ---------------------------------------------------------------------------
# Unit tests for with_retry()
# ---------------------------------------------------------------------------

def test_with_retry_succeeds_on_first_attempt():
    calls = []
    def fn():
        calls.append(1)
        return "ok"
    result = with_retry(fn, backoff_base=0)
    assert result == "ok"
    assert len(calls) == 1


def test_with_retry_retries_on_failure_then_succeeds():
    """Fails twice, succeeds on third attempt."""
    attempts = []
    def fn():
        attempts.append(1)
        if len(attempts) < 3:
            raise ConnectionError("transient")
        return "ok"
    with patch("resilience.time.sleep"):   # suppress real sleep in tests
        result = with_retry(fn, max_retries=3, backoff_base=0, retry_on=(ConnectionError,))
    assert result == "ok"
    assert len(attempts) == 3


def test_with_retry_raises_retry_error_when_exhausted():
    """All attempts fail — RetryError raised."""
    def fn():
        raise ConnectionError("always fails")
    with patch("resilience.time.sleep"):
        with pytest.raises(RetryError):
            with_retry(fn, max_retries=2, backoff_base=0, retry_on=(ConnectionError,))


def test_send_webhook_raises_notification_error_after_retries():
    """send_webhook wraps RetryError as NotificationError."""
    import requests as req
    with patch("notification_service.requests.post",
               side_effect=req.exceptions.ConnectionError("network down")):
        with patch("resilience.time.sleep"):
            with pytest.raises(NotificationError, match="retries"):
                send_webhook("https://hook.example.com", {"event": "x"})
