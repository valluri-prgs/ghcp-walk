# Backlog — ghcp-walk (Ex12)

## Epic: Improve notification reliability and extensibility

### Issue 1 — Add retry with exponential backoff to send_webhook()
**Acceptance:**
- Retries up to 3 times on HTTP 5xx or ConnectionError
- Backoff: 0.5s, 1s, 2s
- Test: mock 2 failures + 1 success → 1 receipt returned
- Code: `src/notification_service.py` → `send_webhook()`

### Issue 2 — Add push notification channel (FCM stub)
**Acceptance:**
- `send_push(token, title, body)` added alongside existing channels
- `notify_all()` routes `type: push` to new function
- Schema in `schema.py` extended with `PUSH_RECEIPT_SCHEMA`
- Contract test added

### Issue 3 — Async fan-out for notify_all() (ThreadPoolExecutor)
**Acceptance:**
- `notify_all()` dispatches channels concurrently when `async_mode=True`
- Sequential mode preserved as default
- Tests cover both modes
- perf-baseline.md updated with async numbers

### Issue 4 — Rate limiting: max 1 notification per recipient per minute
**Acceptance:**
- In-memory rate limiter keyed on (channel_type, recipient)
- Returns `{"status": "rate_limited"}` receipt when exceeded
- Test covers blocked and allowed cases
- Documented in `ai-track-docs/extending-notification_service.md`

### Issue 5 — Dead letter queue for failed deliveries
**Acceptance:**
- Failed deliveries appended to a `failed_notifications.log` file
- DLQ can be replayed with `replay_dlq()` utility function
- Test verifies failed items written and replayed
