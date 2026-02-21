from datetime import datetime
from zoneinfo import ZoneInfo

from tennis_bot.scheduler import next_release_time, target_slot_from_release


def test_next_release_rounds_to_next_hour_and_within_window() -> None:
    now = datetime(2026, 1, 1, 6, 59, tzinfo=ZoneInfo("Asia/Jerusalem"))
    nxt = next_release_time(now, open_hour=7, close_hour=21)
    assert nxt.hour == 7
    assert nxt.minute == 0


def test_target_slot_is_14_days_ahead_same_hour() -> None:
    release = datetime(2026, 1, 1, 10, 0, tzinfo=ZoneInfo("Asia/Jerusalem"))
    target = target_slot_from_release(release, 14)
    assert target == datetime(2026, 1, 15, 10, 0, tzinfo=ZoneInfo("Asia/Jerusalem"))
