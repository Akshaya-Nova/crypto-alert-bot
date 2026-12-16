"""Command-line interface for the crypto alert bot."""
import argparse
import sys

from cryptobot import __version__
from cryptobot.api import PriceError, get_price
from cryptobot.logsetup import setup_logging
from cryptobot.watcher import Watcher


def build_parser():
    parser = argparse.ArgumentParser(
        prog="cryptobot",
        description="Watch cryptocurrency prices and get alerts.",
    )
    parser.add_argument(
        "--version", action="version", version=f"cryptobot {__version__}"
    )
    commands = parser.add_subparsers(dest="command", required=True)

    price = commands.add_parser("price", help="show the current price of a coin")
    price.add_argument("coin", help="coin id, for example bitcoin")
    price.add_argument("--currency", default="usd", help="default: usd")

    watch = commands.add_parser("watch", help="check a coin on a schedule")
    watch.add_argument("coin", help="coin id, for example bitcoin")
    watch.add_argument("--currency", default="usd", help="default: usd")
    watch.add_argument("--above", type=float, help="alert at or above this price")
    watch.add_argument("--below", type=float, help="alert at or below this price")
    watch.add_argument(
        "--interval", type=int, default=60, help="seconds between checks (default 60)"
    )
    watch.add_argument(
        "--checks", type=int, default=None, help="stop after this many checks"
    )
    watch.add_argument("--log-file", default="cryptobot.log", help="log file path")
    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "price":
        try:
            value = get_price(args.coin, args.currency)
        except PriceError as error:
            print(f"Error: {error}", file=sys.stderr)
            return 1
        print(f"{args.coin}: {value:,.2f} {args.currency.upper()}")
        return 0

    if args.command == "watch":
        if args.above is None and args.below is None:
            parser.error("watch needs --above or --below (or both)")
        if args.interval < 1:
            parser.error("--interval must be at least 1 second")
        setup_logging(args.log_file)
        Watcher(args.coin, args.currency, args.above, args.below).run(
            interval_seconds=args.interval, max_checks=args.checks
        )
        return 0

    return 0


if __name__ == "__main__":
    sys.exit(main())