# Part 1 - no diagonals
def count_squares(grid):
    total = 0
    h = len(grid)
    w = len(grid[0])

    for y1 in range(h):
        for x1 in range(w):
            for x2 in range(x1 + 1, w):
                dx = abs(x2 - x1)
                y2 = dx + y1
                if (
                    y2 < h
                    and grid[y1][x1]
                    == grid[y1][x2]
                    == grid[y2][x1]
                    == grid[y2][x2]
                    == "#"
                ):
                    total += 1

    return total


# Part 2 - with diagonals
def count_squares_2(grid):
    total = 0
    h = len(grid)
    w = len(grid[0])

    for y1 in range(h):
        for x1 in range(w):
            for x2 in range(x1 + 1, w):
                dx = abs(x2 - x1)
                y2 = dx + y1
                if (
                    y2 < h
                    and grid[y1][x1]
                    == grid[y1][x2]
                    == grid[y2][x1]
                    == grid[y2][x2]
                    == "#"
                ):
                    total += 1

                for y2 in range(y1 + 1, h):
                    dy = abs(y2 - y1)
                    x3 = x2 - dy
                    y3 = y2 + dx
                    x4 = x3 - dx
                    y4 = y3 - dy
                    if (
                        0 <= x3 < w
                        and 0 <= x4 < w
                        and 0 <= y3 < h
                        and 0 <= y4 < h
                        and grid[y1][x1]
                        == grid[y2][x2]
                        == grid[y3][x3]
                        == grid[y4][x4]
                        == "#"
                    ):
                        total += 1

    return total


grid_raw = """
#.###
.##.#
##.##
.#.#.
.##.#
"""
grid = grid_raw.strip().split("\n")
print("Part 1:", count_squares(grid))
print("Part 2:", count_squares_2(grid))
