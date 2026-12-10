# https://adventofcode.com/2026/day/9
# Completed part 1 on my own
from itertools import product
from sys import setrecursionlimit

setrecursionlimit(25000)  # lmao

type GridPoint = tuple[int, int]
type Grid = dict[GridPoint, str]

DIRECTIONS = [(0, -1), (0, 1), (1, 0), (-1, 0)]

TILES_BY_DIRECTION = {
    (0, -1): ["|", "7", "F"],
    (0, 1): ["|", "L", "J"],
    (-1, 0): ["-", "L", "F"],
    (1, 0): ["-", "7", "J"],
}

CONNECTION_MATRIX = {
    (0, -1): {(0, 1): "|", (1, 0): "L", (-1, 0): "J"},
    (0, 1): {(0, -1): "|", (1, 0): "F", (-1, 0): "7"},
    (1, 0): {(0, -1): "L", (0, 1): "F", (-1, 0): "-"},
    (-1, 0): {(0, 1): "7", (0, -1): "J", (1, 0): "-"},
}

BASE_VALUES = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13, ".": 0, "#": 0}


def parse_grid() -> tuple[Grid, tuple[int, int], int]:
    grid_raw = open("./inputs/day9.txt", "r").read().strip().split("\n")
    grid: Grid = {}
    x, y, broken = 0, 0, 0
    for y, line in enumerate(grid_raw):
        for x, char in enumerate(line):
            if char == "#":
                broken += 1
            grid[x, y] = char
    return grid, (x + 1, y + 1), broken


def print_grid(grid: Grid, dimensions: tuple[int, int]):
    for p in grid:
        if p[0] == dimensions[0] - 1:
            print(grid[p])
            continue
        print(grid[p], end=" ")


def add_points(a: GridPoint, b: GridPoint) -> GridPoint:
    return a[0] + b[0], a[1] + b[1]


def is_point_open(n: GridPoint, grid: Grid, connectors: list[str]) -> bool:
    return n in grid and grid[n] != "#" and grid[n] in connectors + ["."]


def get_open_directions(p: GridPoint, grid: Grid) -> list[GridPoint]:
    directions = []

    for d in DIRECTIONS:
        n = add_points(p, d)
        if is_point_open(n, grid, TILES_BY_DIRECTION[d]):
            directions.append(d)

    return directions


def calculate_print_time(grid) -> int:
    return sum(BASE_VALUES[grid[p]] * (1 + p[0] * 1000 + p[1]) for p in grid)


def partial_repair(grid: Grid) -> None:
    gridHasUpdates = True
    while gridHasUpdates:
        gridHasUpdates = False
        for p in grid:
            if grid[p] != ".":
                continue

            directions = get_open_directions(p, grid)
            if len(directions) == 2:
                grid[p] = CONNECTION_MATRIX[directions[0]][directions[1]]
                gridHasUpdates = True
                continue

            for d1, d2 in product(directions, repeat=2):
                n1, n2 = add_points(p, d1), add_points(p, d2)
                if d1 == d2 or grid[n1] == "." or grid[n2] == ".":
                    continue
                grid[p] = CONNECTION_MATRIX[d1][d2]
                gridHasUpdates = True


def full_repair(
    p: GridPoint, grid: Grid, visited: set[GridPoint], direction: GridPoint
) -> bool:
    if len(visited) == (dimensions[0] * dimensions[1]) - broken:
        return True
    if p in visited:
        return False

    ov = grid[p]
    directions = get_open_directions(p, grid)

    for d in directions:
        n = add_points(p, d)

        if d == (-direction[0], -direction[1]):
            continue

        if ov == ".":
            candidate = CONNECTION_MATRIX[-direction[0], -direction[1]][d]
            grid[p] = candidate
            t = add_points(p, (0, -1))
            b = add_points(p, (0, 1))
            l = add_points(p, (-1, 0))
            r = add_points(p, (1, 0))
            if (
                t in grid
                and t not in visited
                and grid[t] != "#"
                and len(get_open_directions(t, grid)) < 2
            ):
                continue
            if (
                b in grid
                and b not in visited
                and grid[b] != "#"
                and len(get_open_directions(b, grid)) < 2
            ):
                continue
            if (
                l in grid
                and l not in visited
                and grid[l] != "#"
                and len(get_open_directions(l, grid)) < 2
            ):
                continue
            if (
                r in grid
                and r not in visited
                and grid[r] != "#"
                and len(get_open_directions(r, grid)) < 2
            ):
                continue
            partial_repair(grid)

        v = grid[p]
        if v not in TILES_BY_DIRECTION[(-d[0], -d[1])] or not full_repair(
            n, grid, visited.union({p}), d
        ):
            continue

        return True
    grid[p] = ov
    return False


grid, dimensions, broken = parse_grid()
partial_repair(grid)
print("Part 1:", calculate_print_time(grid))

full_repair((0, 0), grid, set(), (-1, 0))
print("Part 2:", calculate_print_time(grid))
