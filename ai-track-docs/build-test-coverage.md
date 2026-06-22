# Build & Test Baseline — Coverage

## Commands

```bash
# Run tests with coverage
python3 -m pytest tests/ -v --cov=src --cov-report=term-missing

# Generate HTML report
python3 -m pytest tests/ --cov=src --cov-report=html
open htmlcov/index.html
```

## Baseline Coverage (Ex2)

| File | Stmts | Miss | Cover | Missing lines |
|------|-------|------|-------|---------------|
| `src/notification_service.py` | 38 | 8 | **79%** | 25, 34, 36, 44, 46, 64-68 |
| `src/schema.py` | 3 | 3 | **0%** | 3-24 |
| **TOTAL** | **41** | **11** | **73%** | |

## Coverage PR Snippet Template

```
Coverage: 73% total (notification_service.py: 79%, schema.py: 0%)
Command:  python3 -m pytest tests/ --cov=src --cov-report=term-missing
Gaps:     validation branches (lines 25,34,36,44,46) and schema module
```

## Uncovered paths to address

- `notification_service.py:25` — `ValueError` for invalid webhook URL
- `notification_service.py:34,36` — `ValueError` for bad email/subject
- `notification_service.py:44,46` — `ValueError` for bad phone/message
- `notification_service.py:64-68` — `notify_all` webhook branch + unknown channel
- `schema.py` — not yet imported by tests
