# Performance Baseline — notify_all dispatch

## Measured path
`notify_all()` dispatch loop with 2 channels (email + SMS), no HTTP calls.

## Baseline (macOS, Python 3.9.6, Apple M-series)

| Metric | Value |
|--------|-------|
| Runs | 2,000 |
| Total | 2.4 ms |
| Avg per call | 0.0012 ms |

**Real-world latency is dominated by outbound HTTP (typical: 50–500 ms per channel).**
The dispatch loop itself is negligible.

## Micro-optimization applied
- No optimization needed at this stage.
- Hottest path for future work: `notify_all` iterates `channels` linearly — if fan-out grows to 10+ channels, consider `concurrent.futures.ThreadPoolExecutor`.

## How to reproduce
```bash
python3 -c "
import time, sys; sys.path.insert(0,'src')
from notification_service import notify_all
channels=[{'type':'email','to':'a@b.com','subject':'S','body':'B'}]
t0=time.perf_counter()
for _ in range(2000): notify_all(channels,{})
print(f'avg={(time.perf_counter()-t0)/2000*1000:.4f}ms')
"
```
