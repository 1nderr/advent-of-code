# https://adventofcode.com/2026/day/3
# Completed both parts on my own
def count_straight_squares(grid):
    total = 0
    n = len(grid)

    for y1 in range(n):
        for x1 in range(n):
            for x2 in range(x1 + 1, n):
                dx = x2 - x1
                y2 = dx + y1
                if (
                    y2 < n
                    and grid[y1][x1] == "#"
                    and grid[y1][x2] == "#"
                    and grid[y2][x1] == "#"
                    and grid[y2][x2] == "#"
                ):
                    total += 1

    return total


def count_all_squares(grid):
    total = 0
    n = len(grid)

    for y1 in range(n):
        for x1 in range(n):
            for x2 in range(x1 + 1, n):
                dx = x2 - x1
                y2 = dx + y1
                if (
                    y2 < n
                    and grid[y1][x1] == "#"
                    and grid[y1][x2] == "#"
                    and grid[y2][x1] == "#"
                    and grid[y2][x2] == "#"
                ):
                    total += 1

                for y2 in range(y1 + 1, n):
                    dy = y2 - y1
                    x3 = x2 - dy
                    y3 = y2 + dx
                    x4 = x3 - dx
                    y4 = y3 - dy
                    if (
                        0 <= x4
                        and y3 < n
                        and grid[y1][x1] == "#"
                        and grid[y2][x2] == "#"
                        and grid[y3][x3] == "#"
                        and grid[y4][x4] == "#"
                    ):
                        total += 1

    return total


grid = open("day3.txt", "r").read().strip().split("\n")
print("Part 1:", count_straight_squares(grid))
print("Part 2:", count_all_squares(grid))
