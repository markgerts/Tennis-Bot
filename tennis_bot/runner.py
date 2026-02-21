from __future__ import annotations

from datetime import datetime
import time

from .config import BotConfig
from .provider import BookingProvider, BookingRequest
from .scheduler import next_release_time, target_slot_from_release


class BookingRunner:
    def __init__(self, config: BotConfig, provider: BookingProvider):
        self.config = config
        self.provider = provider

    def run_forever(self) -> None:
        while True:
            now = datetime.now(self.config.timezone)
            release = next_release_time(
                now,
                open_hour=self.config.open_hour,
                close_hour=self.config.close_hour,
            )

            wait_seconds = max((release - now).total_seconds(), 0)
            if wait_seconds > 0:
                print(f"Waiting {int(wait_seconds)}s until release window at {release.isoformat()}")
                time.sleep(min(wait_seconds, self.config.poll_seconds))
                continue

            slot = target_slot_from_release(release, self.config.advance_days)
            request = BookingRequest(slot_time=slot, preferred_courts=self.config.courts)
            success = self.provider.book_slot(request)
            print(f"Booking attempt at release={release.isoformat()} success={success}")

            time.sleep(self.config.poll_seconds)
