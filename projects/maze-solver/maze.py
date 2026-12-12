"""Generate a random maze and solve it with BFS or A*, printed in the terminal."""
import argparse
import heapq
import random
from collections import deque

WALL, OPEN, PATH, SEEN = "█", " ", "•", "·"


def generate(width, height, rng):
    """Carve a perfect maze with an iterative depth-first search (recursive backtracker)."""
    rows, cols = 2 * height + 1, 2 * width + 1
    grid = [[WALL] * cols for _ in range(rows)]
    start = (1, 1)
    grid[1][1] = OPEN
    stack = [start]
    while stack:
        r, c = stack[-1]
        neighbours = [(r + dr, c + dc) for dr, dc in ((-2, 0), (2, 0), (0, -2), (0, 2))
                      if 0 < r + dr < rows and 0 < c + dc < cols and grid[r + dr][c + dc] == WALL]
        if not neighbours:
            stack.pop()
            continue
        nr, nc = rng.choice(neighbours)
        grid[(r + nr) // 2][(c + nc) // 2] = OPEN  # knock down the wall between the two cells
        grid[nr][nc] = OPEN
        stack.append((nr, nc))
    return grid


def neighbours(grid, cell):
    r, c = cell
    for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        if grid[r + dr][c + dc] != WALL:
            yield r + dr, c + dc


def bfs(grid, start, goal):
    came_from = {start: None}
    queue = deque([start])
    while queue:
        cell = queue.popleft()
        if cell == goal:
            break
        for nxt in neighbours(grid, cell):
            if nxt not in came_from:
                came_from[nxt] = cell
                queue.append(nxt)
    return came_from


def astar(grid, start, goal):
    def h(cell):  # Manhattan distance never overestimates on a 4-connected grid
        return abs(cell[0] - goal[0]) + abs(cell[1] - goal[1])

    came_from, cost = {start: None}, {start: 0}
    frontier = [(h(start), start)]
    while frontier:
        _, cell = heapq.heappop(frontier)
        if cell == goal:
            break
        for nxt in neighbours(grid, cell):
            new_cost = cost[cell] + 1
            if nxt not in cost or new_cost < cost[nxt]:
                cost[nxt] = new_cost
                came_from[nxt] = cell
                heapq.heappush(frontier, (new_cost + h(nxt), nxt))
    return came_from


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--width", type=int, default=20, help="maze width in cells")
    parser.add_argument("--height", type=int, default=10, help="maze height in cells")
    parser.add_argument("--seed", type=int, help="random seed, for repeatable mazes")
    parser.add_argument("--algo", choices=["bfs", "astar"], default="astar")
    parser.add_argument("--show-explored", action="store_true", help="mark every cell the solver visited")
    args = parser.parse_args()

    grid = generate(args.width, args.height, random.Random(args.seed))
    start, goal = (1, 1), (2 * args.height - 1, 2 * args.width - 1)
    came_from = (bfs if args.algo == "bfs" else astar)(grid, start, goal)

    if args.show_explored:
        for r, c in came_from:
            grid[r][c] = SEEN
    path, cell = [], goal
    while cell is not None:
        path.append(cell)
        cell = came_from[cell]
    for r, c in path:
        grid[r][c] = PATH

    print("\n".join("".join(ch * 2 if ch == WALL else ch + " " for ch in row) for row in grid))
    print(f"{args.algo}: path length {len(path)}, explored {len(came_from)} cells")


if __name__ == "__main__":
    main()
