"""schema.py — shared data-shape contracts for notification payloads."""

NOTIFICATION_PAYLOAD_SCHEMA = {
    "type": "object",
    "required": ["event", "timestamp"],
    "properties": {
        "event":     {"type": "string"},
        "timestamp": {"type": "string"},
        "data":      {"type": "object"},
    },
    "additionalProperties": False,
}

EMAIL_RECEIPT_SCHEMA = {
    "type": "object",
    "required": ["channel", "to", "status"],
    "properties": {
        "channel": {"type": "string", "enum": ["email"]},
        "to":      {"type": "string"},
        "status":  {"type": "string", "enum": ["delivered", "failed"]},
    },
}

SMS_RECEIPT_SCHEMA = {
    "type": "object",
    "required": ["channel", "phone", "status"],
    "properties": {
        "channel": {"type": "string", "enum": ["sms"]},
        "phone":   {"type": "string"},
        "status":  {"type": "string", "enum": ["delivered", "failed"]},
    },
}
