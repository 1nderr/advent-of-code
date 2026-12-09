# https://adventofcode.com/2026/day/3
# Completed both parts on my own
#
# Take the top-left (p1) and top-right (p2) of the potential square.
# Since we are looking for a square, we can use dx to calculate how
# far down the bottom-left (p3) and bottom-right (p4) points will be.
# So take dx, add it to p1's and p2's y-coordinates and then check if
# p3 and p4 exist on the grid. If so, there is a square.
#
# For diagonal squares its the same concept, except the square is
# rotated clockwise. So this means that p2 can be below p1, meaning
# we need to apply the rotation of the top side to the bottom side.
# Adding dx to the p1's and p2's y-coordinates as before still yields
# the correct y-coordinates for p3 and p4. We also need to add -dy to
# p1's and p2's x-coordinates to shift the bottom side towards the left,
# to account for the clockwise rotation.

type GridPoint = tuple[int, int]
type Grid = dict[GridPoint, str]


def add_points(a: GridPoint, b: GridPoint) -> GridPoint:
    return a[0] + b[0], a[1] + b[1]


def subtract_points(a: GridPoint, b: GridPoint) -> GridPoint:
    return a[0] - b[0], a[1] - b[1]


def parse_grid(ignore="") -> Grid:
    grid_raw = open("./inputs/day3.txt", "r").read().strip().split("\n")
    grid: Grid = {}
    for y, line in enumerate(grid_raw):
        for x, char in enumerate(line):
            if char in ignore:
                continue
            grid[x, y] = char
    return grid


def count_squares(grid: Grid, include_diagonals=False) -> int:
    total = 0
    for p1 in grid:
        for p2 in grid:
            dx, dy = subtract_points(p2, p1)
            if dx <= 0 or dy < 0:
                continue

            if not include_diagonals and dy != 0:
                continue

            offset = (-dy, dx)
            p3 = add_points(p1, offset)
            p4 = add_points(p2, offset)
            if p3 in grid and p4 in grid:
                total += 1

    return total


grid = parse_grid(ignore=".")
print("Part 1:", count_squares(grid))
print("Part 2:", count_squares(grid, include_diagonals=True))
