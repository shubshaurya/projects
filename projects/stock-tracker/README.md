# Stock Tracker

A small Tkinter desktop app for keeping an eye on a handful of stocks. Type a ticker, and it fetches
the latest 5-minute intraday prices from [Alpha Vantage](https://www.alphavantage.co/) and adds it to
your watch list. Select a stock to see its most recent closing price and when it was recorded.

## Run

1. Get a free API key at <https://www.alphavantage.co/support/#api-key>.
2. Set it as an environment variable and start the app:

```bash
export ALPHAVANTAGE_API_KEY=your_key_here        # PowerShell: $env:ALPHAVANTAGE_API_KEY="your_key_here"
python stock_tracker.py
```

Requires Python 3 with Tkinter (included in the standard Windows and macOS installers).

## Features

- Search by ticker (button or Enter key)
- Watch list with remove button
- Latest close price and timestamp for the selected stock
- Clear messages for unknown symbols and API rate limits (the free tier allows 25 requests a day)

## How it works

- `urllib` calls the `TIME_SERIES_INTRADAY` endpoint and parses the JSON.
- The newest entry is found by taking the largest timestamp, because ISO timestamps sort correctly as strings.
- The API key comes from the environment, so it never gets committed.
