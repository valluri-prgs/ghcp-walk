# Observability — notify_all

## Log fields emitted

| Event | Level | Fields |
|-------|-------|--------|
| Dispatch start | INFO | `op=start channel_count=N` |
| Dispatch complete | INFO | `op=complete delivered=N elapsed_ms=X.XX` |
| Unknown channel | WARN | `op=skip unknown_channel_type=X` |
| Email sent | INFO | `op=send to=X subject=X` |
| SMS sent | INFO | `op=send phone=X` |

## How to view

```bash
# Enable INFO logging in a script
import logging
logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s %(message)s")
```

## Example output

```
INFO notification_service notify_all op=start channel_count=2
INFO notification_service email op=send to=alice@example.com subject=Welcome
INFO notification_service sms op=send phone=+1234567890
INFO notification_service notify_all op=complete delivered=2 elapsed_ms=0.04
```
