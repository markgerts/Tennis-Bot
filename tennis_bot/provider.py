from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import Protocol


@dataclass(frozen=True)
class BookingRequest:
    slot_time: datetime
    preferred_courts: tuple[str, ...]


class BookingProvider(Protocol):
    def book_slot(self, request: BookingRequest) -> bool:
        """Attempt booking. Return True on success."""


class DryRunProvider:
    def book_slot(self, request: BookingRequest) -> bool:
        print(
            "[DRY RUN] Booking attempt:",
            f"slot={request.slot_time.isoformat()}",
            f"courts={','.join(request.preferred_courts)}",
        )
        return True


class FizikalProvider:
    def book_slot(self, request: BookingRequest) -> bool:
        raise NotImplementedError(
            "Fizikal integration not implemented yet. "
            "Implement endpoint calls with your authenticated session details."
        )
