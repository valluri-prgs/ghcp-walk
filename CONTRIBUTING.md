# Contributing to ghcp-walk

## Walk Workflow (plan-first, evidence-backed)

This project follows the **GHCP Walk** methodology.

### Before writing any code

1. **Write a plan** — list the files to change, the reason, and expected impact.
2. **Ask Copilot to generate diffs file-by-file** from your plan. Review each diff before accepting.
3. **Run tests** after each file change to keep CI green.

### PR expectations

Every PR must include:
- A written plan (inline summary or linked doc)
- Test evidence (`pytest` output or coverage %)
- Risk level (low/medium/high)
- Rollback command

### Branching strategy

```
main
 └── walk/ex<N>-<slug>  ← chained from previous exercise branch
```

### Test command

```bash
python3 -m pytest tests/ -v --cov=src --cov-report=term-missing
```

### Lint check

```bash
python3 -m pyflakes src/ tests/
```

---

## Onboarding prompt (paste into Copilot Chat to orient quickly)

```
You are helping me work on the ghcp-walk notification service.
Key files:
  src/notification_service.py — main logic (send_email, send_sms, send_webhook, notify_all)
  src/schema.py               — JSON schema contracts
  tests/test_notification_service.py — unit tests (mocked)
Always:
  1. Write a plan before any diffs
  2. Change files one at a time
  3. Keep all tests green
  4. Include coverage evidence in the PR
```
