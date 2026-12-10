# https://adventofcode.com/2026/day/3

from math import prod

type GridPoint = tuple[int, int]
type Grid = dict[GridPoint, str]
type GridList = list[tuple[Grid, list[GridPoint]]]


DIRECTIONS = [(0, -1), (0, 1), (1, 0), (-1, 0)]


def add_points(a: GridPoint, b: GridPoint) -> GridPoint:
    return a[0] + b[0], a[1] + b[1]


def parse_grid() -> GridList:
    grid_raw = open("./inputs/day10.txt", "r").read().strip().split("\n")
    grids: GridList = []
    grid: Grid = {}
    robots: list[GridPoint] = []

    for y, line in enumerate(grid_raw):
        if line == "":
            grids.append((grid, robots))
            grid = {}
            robots = []

        for x, char in enumerate(line):
            if char == "@":
                robots.append((x, y))
            grid[x, y] = char

    grids.append((grid, robots))
    return grids


def bfs(robot, grid):
    visited = []
    queue = [[robot]]

    while queue:
        path = queue.pop(0)
        tile = path[-1]
        for d in DIRECTIONS:
            n = add_points(tile, d)
            if n not in grid or grid[n] == "#":
                continue
            if grid[n] == "S":
                return path
            if n not in visited:
                visited.append(n)
                queue.append(path + [n])

    return []


grids = parse_grid()
print(
    "Part 1:",
    prod([sum([len(bfs(robot, grid)) for robot in robots]) for grid, robots in grids]),
)
