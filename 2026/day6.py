# https://adventofcode.com/2026/day/6
# Completed part 1 on my own
from math import sqrt


def parse_lights():
    lights = {}

    for light in open("day6.txt", "r").read().strip().split("\n"):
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


# To find the center point of a grid, you can loop through all
# the points and do a BFS outwards from each point, tracking
# the path you took to the edge. You return the path to the edge
# and then check if the length of it is equal to the radius of
# the grid. If so, then you have found the center of the grid.
def find_center(lights):
    radius = int(sqrt(len(lights)) // 2) + 1
    for id in lights:
        if len(lights[id]) < 4:
            continue

        if len(bfs(id, lights)) == radius:
            return id


# This is a modified version of BFS where instead of the
# queue tracking nodes, it tracks paths. This lets you
# build the path as you do the search. This allows us to
# find the distance of a node from the edge to then calculate
# if that node is at the center.
def bfs(id, lights):
    visited = []
    queue = [[id]]

    while queue:
        path = queue.pop(0)
        i = path[-1]
        if len(lights[i]) < 4:
            return path
        for cid in lights[i]:
            if cid not in visited:
                visited.append(cid)
                queue.append(path + [cid])

    return []


lights = parse_lights()
center = find_center(lights)
print("Part 1:", center)
