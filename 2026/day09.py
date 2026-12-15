# https://adventofcode.com/2026/day/9
# Completed part 1 on my own
# Completed part 2 on my own but its incredibly slow
#
# For part 1, we are taking the grid and doing a partial repair. This means
# that we are filling in as much of the grid as we can without guessing. We
# can figure out what a tile is supposed to be by looking at its neighbors.
# If a tile has two neighbors that are not "#" or ".", then we can deduce
# the value of the tile by figuring out which value would connect it to its
# neighbors. So for example, if the upper neighbor is "|" and the bottom
# neighbor is also "|", then we know that the tile must also be "|". You
# continue to make these deductions on the grid until you cannot make anymore.
# One special case is when a tile only has one connectable neighbor but is
# on the edge of the grid or next to a "#". In such a case, we can still make
# a deduction. So for example, if a tile had a left neighbor "-", but was
# blocked from connecting to the top and the right, then the value of the tile
# must be "7".
#
# The code starts by taking a tile, then finds the neighbors it can connect
# to, and then uses the above process to figure out the tile's value. It
# updates the tile in place and continues looping until no changes can be
# made to the grid. Then it computes the cost of the grid as described by
# the problem statement.
#
# For part 2, we now know that the grid must complete a full loop. To solve
# this part, I thought about how I solve sodoku puzzles by guessing. Using the
# partially repaired grid, we can use a guess and backtrack technique to fill
# in the rest of the grid. We can do this by going to each "." tile and taking
# a guess as to what its value is. We update the grid and then we continue to
# the next tile. We do this recursively, until we have found the start of the
# grid. This means that we have completed a full loop of the grid and it has
# been filled out correctly. This is incredibly slow because you are essentially
# having to look at every state of the grid until there is one with a full loop.
# One thing that makes this faster is to check if a guess has created any dead
# ends or cycles. I implemented the former, but not the latter.


from itertools import product
from sys import setrecursionlimit

from utils.grid import Grid, GridPoint, add_points

setrecursionlimit(25000)  # lmao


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
    grid_raw = open("./inputs/day09.txt", "r").read().strip().split("\n")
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


def is_point_open(n: GridPoint, grid: Grid, connectors: list[str]) -> bool:
    return n in grid and grid[n] != "#" and grid[n] in connectors + ["."]


def get_open_directions(p: GridPoint, grid: Grid) -> list[GridPoint]:
    directions: list[GridPoint] = []

    for d in DIRECTIONS:
        n = add_points(p, d)
        if is_point_open(n, grid, TILES_BY_DIRECTION[d]):
            directions.append(d)

    return directions


def calculate_print_time(grid: Grid) -> int:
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

_ = full_repair((0, 0), grid, set(), (-1, 0))
print("Part 2:", calculate_print_time(grid))
