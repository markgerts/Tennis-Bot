from __future__ import annotations

from dataclasses import dataclass
import os
from zoneinfo import ZoneInfo


@dataclass(frozen=True)
class BotConfig:
    timezone: ZoneInfo
    courts: tuple[str, ...]
    open_hour: int
    close_hour: int
    advance_days: int
    poll_seconds: int



def load_config() -> BotConfig:
    tz = os.getenv("TZ", "Asia/Jerusalem")
    courts = tuple(x.strip() for x in os.getenv("COURTS", "2,3").split(",") if x.strip())
    open_hour = int(os.getenv("OPEN_HOUR", "7"))
    close_hour = int(os.getenv("CLOSE_HOUR", "21"))
    advance_days = int(os.getenv("ADVANCE_DAYS", "14"))
    poll_seconds = int(os.getenv("POLL_SECONDS", "20"))

    if not courts:
        raise ValueError("COURTS cannot be empty")
    if open_hour < 0 or close_hour > 23 or open_hour > close_hour:
        raise ValueError("OPEN_HOUR/CLOSE_HOUR are invalid")
    if advance_days <= 0:
        raise ValueError("ADVANCE_DAYS must be positive")
    if poll_seconds <= 0:
        raise ValueError("POLL_SECONDS must be positive")

    return BotConfig(
        timezone=ZoneInfo(tz),
        courts=courts,
        open_hour=open_hour,
        close_hour=close_hour,
        advance_days=advance_days,
        poll_seconds=poll_seconds,
    )
