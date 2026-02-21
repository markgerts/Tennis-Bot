# Tennis Bot (Fizikal starter)

This repository contains an **MVP starter** for an automatic tennis-court booking bot based on your rules:

- Single user.
- Auto-book court **2 or 3**.
- Booking opens **14 days in advance**, every full hour.
- Relevant opening hours: **07:00-21:00**.

> Important: this project currently includes a pluggable provider layer and a working scheduler. You still need Fizikal-specific API details (or reliable web endpoints) to perform real bookings.

## What is implemented

- Hourly scheduler that wakes up on opening boundaries.
- Slot-calculation logic for `now + 14 days` at the same rounded hour.
- Provider interface to plug real booking logic.
- `DryRunProvider` so you can test behavior safely.
- CLI entrypoint.

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m tennis_bot --dry-run
```

## Environment variables

- `TZ` (default: `Asia/Jerusalem`)
- `COURTS` (default: `2,3`)
- `OPEN_HOUR` (default: `7`)
- `CLOSE_HOUR` (default: `21`)
- `ADVANCE_DAYS` (default: `14`)
- `POLL_SECONDS` (default: `20`)

## Next integration step for Fizikal

Because Fizikal API documentation is not publicly available in this repo, the practical next step is:

1. Capture your own authenticated app traffic (Charles/Proxyman/mitmproxy on your own account).
2. Identify booking endpoints and required headers/tokens.
3. Implement `FizikalProvider.book_slot(...)` in `tennis_bot/provider.py`.
4. Run in dry-run first, then live mode.

## Safety recommendation

Start with a mode that sends a notification before final booking, then switch to full automation only after validating reliability.
