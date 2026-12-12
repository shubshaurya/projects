# Game of Life

An interactive version of John Conway's cellular automaton, in one HTML file with no libraries.
Open `index.html` in a browser.

## Controls

- **Click or drag** on the board to draw or erase cells
- **Play / Pause** (or Space), **Step** one generation, **Random** fill, **Clear**
- **Place a pattern:** choose glider, spaceship, pulsar, Gosper glider gun or R-pentomino, then click where to put it
- **Speed** slider: 1–60 generations per second

## Rules

Each generation, a live cell with 2 or 3 live neighbours survives and a dead cell with exactly 3 live
neighbours is born. All other cells die or stay dead. The board wraps around at the edges.

## Details

- Cells are coloured by age: newborns are bright cyan and long-lived cells turn violet, so stable
  structures stand out from active regions.
- State is a `Uint16Array` of cell ages, drawn to a `<canvas>` on each `requestAnimationFrame` tick.
