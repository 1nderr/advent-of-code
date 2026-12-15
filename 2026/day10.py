# https://adventofcode.com/2026/day/10
# Completed part 1 on my own
# Completed part 2 on my own but needed help with the heuristic and optimization
#
# For part 1, I decided to use BFS to find the shortest path for each of the robots
# in each group. I utilized the same BFS I used on day 6 for the lights. Essentially,
# we do a BFS and keep track of the path as we go. Once we've found the destination,
# the recursion bottoms out and returns the path. I could have used Dijkstra's algo
# for this but the graph in the problem wasn't weighted, so using BFS doesn't make
# much of a difference (in fact, BFS is just Dijkstra's except all the edge weights
# are set to 1).
#
# For part 2, I had to use A* to come up with the shortest path to get them all in
# the shelters. The code is honestly super slow. The heuristic I used is the maximum
# manhattan distance any one robot is from a shelter.

from dataclasses import dataclass
from math import prod
from queue import PriorityQueue

from utils.grid import Grid, GridPoint, add_points

DIRECTIONS = [(0, -1), (0, 1), (1, 0), (-1, 0)]

type GridList = list[tuple[Grid, list[GridPoint], list[GridPoint]]]


@dataclass
class RobotsState:
    robots: list[GridPoint]
    depth: int
    f: int

    def __lt__(self, other: RobotsState) -> bool:
        if self.f == other.f:
            return self.depth < other.depth
        return self.f < other.f


def parse_grid() -> GridList:
    grid_raw = open("./inputs/day10.txt", "r").read().strip().split("\n")
    grids: GridList = []
    grid: Grid = {}
    robots: list[GridPoint] = []
    shelters: list[GridPoint] = []

    for y, line in enumerate(grid_raw):
        if line == "":
            grids.append((grid, robots, shelters))
            grid = {}
            robots = []
            shelters = []

        for x, char in enumerate(line):
            if char == "@":
                robots.append((x, y))
            if char == "S":
                shelters.append((x, y))
            grid[x, y] = char

    grids.append((grid, robots, shelters))
    return grids


def bfs(robot: GridPoint, grid: Grid) -> list[GridPoint]:
    visited: list[GridPoint] = []
    frontier = [[robot]]

    while frontier:
        path = frontier.pop(0)
        tile = path[-1]
        for d in DIRECTIONS:
            n = add_points(tile, d)
            if n not in grid or grid[n] == "#":
                continue
            if grid[n] == "S":
                return path
            if n not in visited:
                visited.append(n)
                frontier.append(path + [n])

    return []


def heuristic(robots: list[GridPoint], shelters: list[GridPoint]):
    return max(
        abs(robots[i][0] - shelters[i][0]) + abs(robots[i][1] - shelters[i][1])
        for i in range(len(robots))
    )


def are_robots_in_shelter(robots: list[GridPoint], shelters: list[GridPoint]):
    for start, end in zip(robots, shelters):
        if start != end:
            return False
    return True


def move_robots(
    robots: list[GridPoint], direction: tuple[int, int], grid: Grid
) -> list[GridPoint]:
    new_robots: list[GridPoint] = []
    for robot in robots:
        next_pos = add_points(robot, direction)

        if next_pos not in grid or grid[next_pos] == "#":
            new_robots.append(robot)
            continue

        new_robots.append(next_pos)

    return new_robots


def astar(grid: Grid, robots: list[GridPoint], shelters: list[GridPoint]) -> int:
    frontier = PriorityQueue[RobotsState]()
    frontier.put(RobotsState(robots, 0, 0))
    visited = set[tuple[GridPoint, ...]]()

    while not frontier.empty():
        current_state = frontier.get()

        if are_robots_in_shelter(current_state.robots, shelters):
            return current_state.depth

        if tuple(current_state.robots) in visited:
            continue

        visited.add(tuple(current_state.robots))

        for direction in DIRECTIONS:
            robots = move_robots(current_state.robots, direction, grid)
            depth = current_state.depth + 1
            f = heuristic(robots, shelters) + depth
            new_state = RobotsState(robots, depth, f)

            if tuple(robots) not in visited:
                frontier.put(new_state)

    return -1


grids = parse_grid()
print(
    "Part 1:",
    prod(
        [sum([len(bfs(start, grid)) for start in starts]) for grid, starts, _ in grids]
    ),
)

print(
    "Part 2:",
    prod([astar(grid, starts, ends) for grid, starts, ends in grids]),
)
