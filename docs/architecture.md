# Architecture — ghcp-walk (Notification Service)

## Component Map

```
src/
  notification_service.py   ← orchestration layer (notify_all, send_*)
  schema.py                 ← shared JSON schema contracts
tests/
  test_notification_service.py  ← unit tests (mocked)
```

## Entry Points

| File | Symbol | Purpose |
|------|--------|---------|
| `src/notification_service.py` | `notify_all(channels, payload)` | Fan-out dispatcher |
| `src/notification_service.py` | `send_email(to, subject, body)` | Email channel |
| `src/notification_service.py` | `send_sms(phone, message)` | SMS channel |
| `src/notification_service.py` | `send_webhook(url, payload)` | Webhook channel |
| `src/schema.py` | `NOTIFICATION_PAYLOAD_SCHEMA` | Shared payload contract |

## Data-Flow

```
Caller
  │
  ▼
notify_all(channels, payload)
  ├─► send_email()  ──► (simulated SMTP)
  ├─► send_sms()    ──► (simulated SMS gateway)
  └─► send_webhook() ─► requests.post(url) ──► External webhook endpoint
```

## Dependency Graph

```
notification_service.py
  └── requests  (HTTP, runtime)
  └── schema.py (contracts, internal)
tests/
  └── notification_service.py
  └── pytest, unittest.mock (test only)
```

## How to validate diagram renders

```bash
# Mermaid CLI (optional)
npm install -g @mermaid-js/mermaid-cli
mmdc -i docs/architecture.md -o docs/architecture.png
```

Or paste the mermaid block below into https://mermaid.live to verify:

```mermaid
graph TD
  caller["Caller"] --> notify_all
  notify_all --> send_email["send_email()"]
  notify_all --> send_sms["send_sms()"]
  notify_all --> send_webhook["send_webhook()"]
  send_webhook --> ext["External Webhook"]
  send_email --> smtp["Simulated SMTP"]
  send_sms --> sms_gw["Simulated SMS Gateway"]
```
