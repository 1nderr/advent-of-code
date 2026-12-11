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

    tile = grid[p]
    directions = get_open_directions(p, grid)
    backwards = (-direction[0], -direction[1])
    visited.add(p)

    for d in directions:
        # We don't want to go back in the direction we came from
        if d == backwards:
            continue

        n = add_points(p, d)

        # If we are at a . then we need to guess. So we pick the character that
        # goes in the current direction and connects to the direction we came
        # from. Otherwise, we don't take a guess
        if tile == ".":
            grid[p] = CONNECTION_MATRIX[backwards][d]

            # After taking a guess, we need to check the neighbors of the guessed
            # tile have not become dead-ends as a result.
            skip = False
            for d2 in DIRECTIONS:
                n2 = add_points(p, d2)
                is_dead_end = len(get_open_directions(n2, grid)) < 2
                if n2 in grid and grid[n2] != "#" and is_dead_end:
                    skip = True
                    break
            if skip:
                grid[p] = tile
                continue

        # Checks if the current tile actually connects us to the direction we
        # want to go in. Otherwise, we don't even attempt the walk
        if grid[p] not in TILES_BY_DIRECTION[(-d[0], -d[1])]:
            continue

        if full_repair(n, grid, visited, d):
            return True

    visited.discard(p)
    grid[p] = tile
    return False


grid, dimensions, broken = parse_grid()

partial_repair(grid)
print("Part 1:", calculate_print_time(grid))

full_repair((0, 0), grid, set(), (-1, 0))
print("Part 2:", calculate_print_time(grid))
