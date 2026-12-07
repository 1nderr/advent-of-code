# https://adventofcode.com/2026/day/6
# Completed part 1 on my own
from math import sqrt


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


max_length = int(sqrt(len(lights)) // 2) + 1
for id in lights:
    if len(lights[id]) < 4:
        continue

    if len(bfs(id, lights)) == max_length:
        print("Part 1:", id)
        break
