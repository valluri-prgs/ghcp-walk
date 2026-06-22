"""resilience.py — lightweight retry-with-backoff helper."""

import logging
import time
from typing import Callable, TypeVar

logger = logging.getLogger(__name__)

T = TypeVar("T")

# Tuning parameters (documented for rollback guidance)
DEFAULT_MAX_RETRIES = 3
DEFAULT_BACKOFF_BASE = 0.5   # seconds; doubles each attempt: 0.5, 1.0, 2.0


class RetryError(Exception):
    """Raised when all retry attempts are exhausted."""


def with_retry(
    fn: Callable[[], T],
    *,
    max_retries: int = DEFAULT_MAX_RETRIES,
    backoff_base: float = DEFAULT_BACKOFF_BASE,
    retry_on: tuple = (Exception,),
) -> T:
    """Call fn(), retrying up to max_retries times with exponential backoff.

    Args:
        fn:           Zero-argument callable to invoke.
        max_retries:  Maximum number of retry attempts (default 3).
        backoff_base: Base sleep time in seconds; doubles each retry (default 0.5).
        retry_on:     Tuple of exception types that trigger a retry.

    Returns:
        The return value of fn() on success.

    Raises:
        RetryError: if all attempts fail.
    """
    last_exc: Exception | None = None
    for attempt in range(1, max_retries + 2):   # +2: initial call + retries
        try:
            return fn()
        except retry_on as exc:
            last_exc = exc
            if attempt > max_retries:
                break
            sleep = backoff_base * (2 ** (attempt - 1))
            logger.warning(
                "with_retry attempt=%d/%d failed=%s sleeping=%.2fs",
                attempt, max_retries + 1, type(exc).__name__, sleep,
            )
            time.sleep(sleep)
    raise RetryError(f"All {max_retries + 1} attempts failed") from last_exc
