# Projects

A collection of small, self-contained projects in Python and JavaScript. Each one runs with no
third-party dependencies: Python's standard library or a plain browser.

| Project | Language | What it does |
|---|---|---|
| [Stock Tracker](projects/stock-tracker) | Python · Tkinter | Desktop app that looks up live intraday stock prices from the Alpha Vantage API |
| [Maze Solver](projects/maze-solver) | Python · CLI | Generates random mazes and solves them with BFS or A*, drawn in the terminal |
| [Game of Life](projects/game-of-life) | JavaScript · Canvas | Interactive Conway's Game of Life with drawing, classic patterns and age-coloured cells |

## Quick start

```bash
# Maze Solver
python projects/maze-solver/maze.py --width 30 --height 12 --show-explored

# Stock Tracker (needs a free API key)
export ALPHAVANTAGE_API_KEY=your_key_here       # PowerShell: $env:ALPHAVANTAGE_API_KEY="your_key_here"
python projects/stock-tracker/stock_tracker.py

# Game of Life: open in any browser
open projects/game-of-life/index.html
```

Each project folder has its own README with details.

## License

[MIT](LICENSE) © Shubham Shaurya
