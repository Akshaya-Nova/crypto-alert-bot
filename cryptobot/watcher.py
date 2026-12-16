"""Run the price check automatically on a schedule."""
import logging
import time

import schedule

from cryptobot.alerts import check_alert, percent_change
from cryptobot.api import PriceError, get_price
from cryptobot.storage import save_price

logger = logging.getLogger("cryptobot")


class Watcher:
    def __init__(self, coin, currency="usd", above=None, below=None):
        self.coin = coin
        self.currency = currency
        self.above = above
        self.below = below
        self.last_price = None

    def check_once(self):
        """Fetch the price once, log it, save it and raise an alert if needed."""
        try:
            price = get_price(self.coin, self.currency)
        except PriceError as error:
            logger.error("%s", error)
            return None

        change = ""
        if self.last_price is not None:
            change = f" ({percent_change(self.last_price, price):+.2f}% since last check)"
        logger.info("%s price: %.2f %s%s", self.coin, price, self.currency.upper(), change)

        save_price(self.coin, self.currency, price)
        message = check_alert(price, self.above, self.below)
        if message:
            logger.warning(message)
        self.last_price = price
        return price

    def run(self, interval_seconds=60, max_checks=None):
        """Check the price every interval_seconds until stopped with Ctrl+C."""
        logger.info(
            "Watching %s every %s seconds (press Ctrl+C to stop)",
            self.coin,
            interval_seconds,
        )
        counter = {"checks": 0}

        def job():
            self.check_once()
            counter["checks"] += 1

        schedule.clear()
        schedule.every(interval_seconds).seconds.do(job)
        job()
        try:
            while max_checks is None or counter["checks"] < max_checks:
                schedule.run_pending()
                time.sleep(1)
        except KeyboardInterrupt:
            logger.info("Stopped by user")