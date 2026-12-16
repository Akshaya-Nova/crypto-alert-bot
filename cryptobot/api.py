"""Fetch live cryptocurrency prices from the CoinGecko public API."""
import requests

API_URL = "https://api.coingecko.com/api/v3/simple/price"


class PriceError(Exception):
    """Raised when a price cannot be fetched."""


def get_price(coin, currency="usd"):
    """Return the current price of a coin as a float."""
    try:
        response = requests.get(
            API_URL,
            params={"ids": coin, "vs_currencies": currency},
            timeout=10,
        )
        response.raise_for_status()
        data = response.json()
    except requests.RequestException as error:
        raise PriceError(f"Could not reach the price service: {error}")

    if coin not in data or currency not in data[coin]:
        raise PriceError(f"Unknown coin or currency: {coin}/{currency}")
    return float(data[coin][currency])