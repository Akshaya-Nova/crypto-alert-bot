"""Decide whether a price should trigger an alert."""


def check_alert(price, above=None, below=None):
    """Return an alert message if the price crosses a threshold, else None."""
    if above is not None and price >= above:
        return f"ALERT: price {price:,.2f} is at or above {above:,.2f}"
    if below is not None and price <= below:
        return f"ALERT: price {price:,.2f} is at or below {below:,.2f}"
    return None


def percent_change(old_price, new_price):
    """Return the percentage change between two prices."""
    if old_price == 0:
        return 0.0
    return (new_price - old_price) / old_price * 100