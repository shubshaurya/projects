# Maze Solver

Generates a random maze and finds the way from the top-left corner to the bottom-right, all in the
terminal. Pure Python, no dependencies.

## Run

```bash
python maze.py                                  # 20x10 maze solved with A*
python maze.py --width 40 --height 15 --seed 7  # bigger, repeatable maze
python maze.py --algo bfs --show-explored       # see how much of the maze BFS searches
```

`•` marks the solution path; with `--show-explored`, `·` marks every cell the solver visited.

## How it works

- **Generation:** an iterative depth-first search ("recursive backtracker") carves passages through a
  grid of walls. It makes a *perfect* maze: exactly one path between any two cells.
- **BFS** explores outward in rings, so it always finds the shortest path but visits many cells.
- **A\*** ranks cells by distance travelled plus Manhattan distance to the goal. It finds the same
  shortest path while usually exploring fewer cells. Run both with the same `--seed` and
  `--show-explored` to compare them.
