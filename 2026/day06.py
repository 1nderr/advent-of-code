# https://adventofcode.com/2026/day/6
# Completed part 1 on my own
# Completed part 2 after a couple hints about finding the relative distances.
# I also technically didn't solve it with code lol
#
# To find the center point of a grid, you can loop through all
# the points and do a BFS outwards from each point, tracking
# the path you took to the edge. You return the path to the edge
# and then check if the length of it is equal to the radius of
# the grid. If so, then you have found the center of the grid.
#
# I used a modified version of BFS where instead of the
# queue tracking nodes, it tracks paths. This lets you
# build the path as you do the search. This allows us to
# find the distance of a node from the edge to then calculate
# if that node is at the center.
#
# For the next part, we have to take the light ids 1, 2, and 3
# and their given coordinates to find the coordinates for id
# 2026. I honestly didn't know how to do any of the fancy
# rotations, flips, and transposes to narrow it down. I just
# found the distance of 2026 to 1, 2, and 3 and then generated a
# list of coordinates that satisfied those manhattan distance
# formulas. Then I just tried one candidate until the website
# said that I was correct. Not proud of this but it worked!

from math import sqrt

type Lights = dict[int, list[int]]


def parse_lights() -> Lights:
    lights: Lights = {}

    for light in open("./inputs/day06.txt", "r").read().strip().split("\n"):
        light_split = light.split("-")
        id = int(light_split[0])
        connections = [int(n) for n in light_split[1].split(",")]

        if id in lights:
            lights[id] = lights[id] + connections
        else:
            lights[id] = connections

        for id_connection in connections:
            if id_connection in lights:
                lights[id_connection].append(id)
            else:
                lights[id_connection] = [id]

    return lights


def find_center(lights: Lights) -> int:
    radius = int(sqrt(len(lights)) // 2) + 1
    for id in lights:
        if len(lights[id]) < 4:
            continue

        if len(bfs(id, lights)) == radius:
            return id
    return 0


def find_candidates(id: int, lights: Lights) -> list[tuple[int, int]]:
    p1 = (47, 30)
    p2 = (29, 59)
    p3 = (56, 35)
    d1 = len(bfs(id, lights, 1))
    d2 = len(bfs(id, lights, 2))
    d3 = len(bfs(id, lights, 3))

    points: list[tuple[int, int]] = []
    for x in range(min(p1[0], p2[0], p3[0]), max(p1[0], p2[0], p3[0])):
        for y in range(min(p1[1], p2[1], p3[1]), max(p1[1], p2[1], p3[1])):
            a = abs(p1[0] - x) + abs(p1[1] - y)
            b = abs(p2[0] - x) + abs(p2[1] - y)
            c = abs(p3[0] - x) + abs(p3[1] - y)
            if a == d1 and b == d2 and c == d3:
                points.append((x, y))
    return points


def bfs(id: int, lights: Lights, other: int | None = None) -> list[int]:
    visited: list[int] = []
    queue = [[id]]

    while queue:
        path = queue.pop(0)
        i = path[-1]
        if len(lights[i]) < 4 and other == None:
            return path
        for cid in lights[i]:
            if cid == other:
                return path
            if cid not in visited:
                visited.append(cid)
                queue.append(path + [cid])

    return []


lights = parse_lights()
print("Part 1:", find_center(lights))
print("Part 2:", find_candidates(2026, lights))
