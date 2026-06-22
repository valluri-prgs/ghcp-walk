"""Contract tests — validate receipt shapes against JSON schemas in src/schema.py."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
import jsonschema
import pytest
from notification_service import send_email, send_sms
from schema import EMAIL_RECEIPT_SCHEMA, SMS_RECEIPT_SCHEMA, NOTIFICATION_PAYLOAD_SCHEMA


def test_email_receipt_matches_schema():
    receipt = send_email("alice@example.com", "Subject", "Body")
    jsonschema.validate(instance=receipt, schema=EMAIL_RECEIPT_SCHEMA)


def test_sms_receipt_matches_schema():
    receipt = send_sms("+1234567890", "Message")
    jsonschema.validate(instance=receipt, schema=SMS_RECEIPT_SCHEMA)


def test_notification_payload_schema_valid():
    valid_payload = {"event": "user.signup", "timestamp": "2026-06-22T00:00:00Z"}
    jsonschema.validate(instance=valid_payload, schema=NOTIFICATION_PAYLOAD_SCHEMA)


def test_notification_payload_schema_rejects_extra_fields():
    bad_payload = {"event": "x", "timestamp": "2026-06-22T00:00:00Z", "extra": "bad"}
    with pytest.raises(jsonschema.ValidationError):
        jsonschema.validate(instance=bad_payload, schema=NOTIFICATION_PAYLOAD_SCHEMA)


def test_notification_payload_schema_rejects_missing_required():
    with pytest.raises(jsonschema.ValidationError):
        jsonschema.validate(instance={"event": "x"}, schema=NOTIFICATION_PAYLOAD_SCHEMA)
