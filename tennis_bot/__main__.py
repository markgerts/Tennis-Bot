from __future__ import annotations

import argparse

from .config import load_config
from .provider import DryRunProvider, FizikalProvider
from .runner import BookingRunner


def main() -> None:
    parser = argparse.ArgumentParser(description="Tennis booking bot")
    parser.add_argument("--dry-run", action="store_true", help="Use dry run provider")
    args = parser.parse_args()

    config = load_config()
    provider = DryRunProvider() if args.dry_run else FizikalProvider()

    runner = BookingRunner(config, provider)
    runner.run_forever()


if __name__ == "__main__":
    main()
