# https://adventofcode.com/2026/day/9

type GridPoint = tuple[int, int]
type Grid = dict[GridPoint, str]

TOP_CONNECTORS = ["F", "7", "|"]
BOT_CONNECTORS = ["J", "L", "|"]
LEFT_CONNECTORS = ["F", "L", "-"]
RIGHT_CONNECTORS = ["J", "7", "-"]


def parse_grid(ignore="") -> tuple[Grid, tuple[int, int]]:
    grid_raw = open("./inputs/day9.txt", "r").read().strip().split("\n")
    grid: Grid = {}
    x, y = 0, 0
    for y, line in enumerate(grid_raw):
        for x, char in enumerate(line):
            if char in ignore:
                continue
            grid[x, y] = char
    return grid, (x + 1, y + 1)


def print_grid(grid: Grid, dimensions: tuple[int, int]):
    for p in grid:
        if p[0] == dimensions[0] - 1:
            print(grid[p])
            continue
        print(grid[p], end=" ")


def add_points(a: GridPoint, b: GridPoint) -> GridPoint:
    return a[0] + b[0], a[1] + b[1]


def check_point(n: GridPoint, grid: Grid, connectors: list[str]) -> bool:
    if n not in grid or grid[n] == "#":
        return False
    if grid[n] in connectors + ["."]:
        return True

    return False


def repair_point(p: GridPoint, grid: Grid) -> bool:
    if grid[p] != ".":
        return False

    top = add_points(p, (0, -1))
    bot = add_points(p, (0, 1))
    left = add_points(p, (-1, 0))
    right = add_points(p, (1, 0))

    is_top_free = check_point(top, grid, ["F", "7", "|"])
    is_bot_free = check_point(bot, grid, ["J", "L", "|"])
    is_left_free = check_point(left, grid, ["F", "L", "-"])
    is_right_free = check_point(right, grid, ["J", "7", "-"])

    candidates = []
    if is_top_free and is_bot_free:
        candidates.append("|")
    if is_top_free and is_right_free:
        candidates.append("L")
    if is_top_free and is_left_free:
        candidates.append("J")
    if is_bot_free and is_right_free:
        candidates.append("F")
    if is_bot_free and is_left_free:
        candidates.append("7")
    if is_left_free and is_right_free:
        candidates.append("-")

    if len(candidates) == 0:
        return False

    elif len(candidates) == 1:
        grid[p] = candidates[0]
        return True

    for candidate in candidates:
        if candidate == "F" and (grid[bot] == "." or grid[right] == "."):
            continue
        if candidate == "7" and (grid[bot] == "." or grid[left] == "."):
            continue
        if candidate == "-" and (grid[left] == "." or grid[right] == "."):
            continue
        if candidate == "L" and (grid[top] == "." or grid[right] == "."):
            continue
        if candidate == "J" and (grid[top] == "." or grid[left] == "."):
            continue
        if candidate == "|" and (grid[top] == "." or grid[bot] == "."):
            continue
        grid[p] = candidate
        return True

    return False


def repair_grid(grid: Grid) -> None:
    deduced = 1

    while deduced != 0:
        deduced = 0
        for p in grid:
            if not repair_point(p, grid):
                continue
            deduced += 1


def calculate_print_time(grid) -> int:
    time = 0
    base_values = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13, ".": 0, "#": 0}

    for p in grid:
        base_value = base_values[grid[p]]
        position_factor = 1 + (p[0] * 1000) + p[1]
        time += base_value * position_factor

    return time


grid, dimensions = parse_grid()
repair_grid(grid)
time = calculate_print_time(grid)
print("Part 1:", time)
