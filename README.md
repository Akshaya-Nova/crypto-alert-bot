# Crypto Alert Bot

A command-line bot that watches cryptocurrency prices on a schedule, raises alerts when a price crosses your thresholds, and keeps a log and a CSV history of every check.

## Features

- Live prices from the free CoinGecko public API
- Automatic scheduling: checks a coin every N seconds
- Alerts when the price goes above or below a target
- Percentage change since the previous check
- Log file (`cryptobot.log`) and price history (`prices.csv`)
- Installable package with a `cryptobot` command (argparse CLI)

## Installation

```bash
git clone https://github.com/Akshaya-Nova/crypto-alert-bot.git
cd crypto-alert-bot
python -m venv .venv
.venv\Scripts\activate        # Windows PowerShell
pip install -e .
```

Requires Python 3.9 or newer.

## Usage

Show the current price of a coin:

```bash
cryptobot price bitcoin
```

Watch a coin every 60 seconds and alert above 100000 or below 50000:

```bash
cryptobot watch bitcoin --above 100000 --below 50000 --interval 60
```

Run a short demo of 3 checks, 5 seconds apart:

```bash
cryptobot watch bitcoin --above 1000 --interval 5 --checks 3
```

Other options:

| Option | Meaning |
|---|---|
| `--currency` | Currency code, default `usd` |
| `--above` / `--below` | Alert thresholds |
| `--interval` | Seconds between checks, default 60 |
| `--checks` | Stop after this many checks |
| `--log-file` | Log file path, default `cryptobot.log` |

You can also run it without installing: `python -m cryptobot price bitcoin`.

Example log output:

```
2026-12-17 03:07:48 | INFO | Watching bitcoin every 5 seconds (press Ctrl+C to stop)
2026-12-17 03:07:49 | INFO | bitcoin price: 43946.00 USD
2026-12-17 03:07:49 | WARNING | ALERT: price 43,946.00 is at or above 1,000.00
```

## Architecture

```mermaid
flowchart LR
    User["User"] --> CLI["cli.py - argparse commands"]
    CLI -->|price| API["api.py - CoinGecko client"]
    CLI -->|watch| Watcher["watcher.py - scheduler"]
    Watcher --> API
    Watcher --> Alerts["alerts.py - thresholds and % change"]
    Watcher --> Storage["storage.py - prices.csv"]
    Watcher --> Logging["logsetup.py - cryptobot.log"]
```

How a `watch` run works:

1. `cli.py` reads the command and options.
2. `watcher.py` uses the `schedule` library to run a check every N seconds.
3. Each check fetches the price (`api.py`), compares it with the previous one and your thresholds (`alerts.py`), saves a row to `prices.csv` (`storage.py`) and writes to the console and log file (`logsetup.py`).
4. Network errors are logged and the bot keeps running.

## Project structure

```
crypto-alert-bot/
├── cryptobot/
│   ├── __init__.py
│   ├── __main__.py
│   ├── alerts.py
│   ├── api.py
│   ├── cli.py
│   ├── logsetup.py
│   ├── storage.py
│   └── watcher.py
├── pyproject.toml
└── README.md
```