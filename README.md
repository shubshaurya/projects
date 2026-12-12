# Projects

A collection of small, self-contained projects in Python and JavaScript. Each one runs with no
third-party dependencies: Python's standard library or a plain browser.

| Project | Language | What it does |
|---|---|---|
| [Stock Tracker](projects/stock-tracker) | Python · Tkinter | Desktop app that looks up live intraday stock prices from the Alpha Vantage API |
| [Maze Solver](projects/maze-solver) | Python · CLI | Generates random mazes and solves them with BFS or A*, drawn in the terminal |
| [Game of Life](projects/game-of-life) | JavaScript · Canvas | Interactive Conway's Game of Life with drawing, classic patterns and age-coloured cells |
| [WatchTogether](projects/watchtogether) | JavaScript | Movie-night picker for couples and groups: swipe, match, vote and spin the wheel |
| [DesiEats](projects/desieats) | JavaScript | Guide to Indian restaurants in Michigan with separate authenticity and overall ratings |
| [Market Time Machine](projects/market-time-machine) | JavaScript · Canvas | 98 years of S&P 500 history as interactive charts, exportable as Instagram posts |

## Quick start

```bash
# Maze Solver
python projects/maze-solver/maze.py --width 30 --height 12 --show-explored

# Stock Tracker (needs a free API key)
export ALPHAVANTAGE_API_KEY=your_key_here       # PowerShell: $env:ALPHAVANTAGE_API_KEY="your_key_here"
python projects/stock-tracker/stock_tracker.py

# Game of Life, WatchTogether, DesiEats, Market Time Machine: open index.html in any browser
open projects/game-of-life/index.html
```

Each project folder has its own README with details.

## License

[MIT](LICENSE) © Shubham Shaurya
