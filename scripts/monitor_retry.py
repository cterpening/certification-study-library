"""Bounded retries for read-only monitor requests, not content validation."""

from __future__ import annotations

from http.client import IncompleteRead
from time import sleep
from typing import Callable, TypeVar
from urllib.error import HTTPError, URLError

T = TypeVar("T")
TRANSIENT_HTTP = {408, 429, 500, 502, 503, 504}
TRANSPORT_ERRORS = (ConnectionError, TimeoutError, IncompleteRead)
REQUEST_ERRORS = (URLError, *TRANSPORT_ERRORS)


def retry_delay(error: Exception) -> float | None:
    if isinstance(error, HTTPError):
        if error.code not in TRANSIENT_HTTP:
            return None
        retry_after = error.headers.get("Retry-After") if error.headers else None
        if retry_after is not None:
            # Don't hammer a provider that asks us to wait beyond this run's
            # short retry budget (or until an HTTP date).
            if not retry_after.isascii() or not retry_after.isdecimal():
                return None
            if len(retry_after) > 2 or int(retry_after) > 2:
                return None
            return max(0.5, float(retry_after))
        return 0.5
    reason = error.reason if isinstance(error, URLError) else error
    return 0.5 if isinstance(reason, TRANSPORT_ERRORS) else None


def retry_transient(operation: Callable[[], T]) -> T:
    """Repeat only the failed request, at most once."""
    try:
        return operation()
    except REQUEST_ERRORS as error:
        delay = retry_delay(error)
        if delay is None:
            raise
        if isinstance(error, HTTPError):
            error.close()
        sleep(delay)
    return operation()
