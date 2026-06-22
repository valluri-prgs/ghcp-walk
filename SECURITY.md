# Security Policy

## Secret hygiene rules

1. No secrets, tokens, or credentials in source code, commits, or prompts.
2. Use environment variables for any credentials.
3. `.gitignore` blocks `.env`, `*.pem`, `*.key`, `credentials.json`.

## Scan step

`pyflakes` runs in CI on every push. For secret scanning, use `gitleaks` or `trufflehog`:

```bash
# gitleaks (local)
brew install gitleaks
gitleaks detect --source . --verbose
```

## Findings (Ex8)

| Finding | File | Action |
|---------|------|--------|
| `'time' imported but unused` | `src/notification_service.py` | Fixed — removed import |
| `redefinition of unused 'pytest'` | `tests/test_notification_service.py` | Fixed — removed duplicate import |

## Reporting a vulnerability

Contact the repo owner directly. Do not open a public issue for security vulnerabilities.
