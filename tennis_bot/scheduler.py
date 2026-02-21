from __future__ import annotations

from datetime import datetime, timedelta


def next_release_time(now: datetime, *, open_hour: int, close_hour: int) -> datetime:
    """Return next in-window full-hour release timestamp in local timezone."""
    current = now.replace(minute=0, second=0, microsecond=0)
    if now > current:
        current += timedelta(hours=1)

    while True:
        if open_hour <= current.hour <= close_hour:
            return current
        current += timedelta(hours=1)


def target_slot_from_release(release_time: datetime, advance_days: int) -> datetime:
    """At release time H, target slot is H at +advance_days days."""
    return release_time + timedelta(days=advance_days)
