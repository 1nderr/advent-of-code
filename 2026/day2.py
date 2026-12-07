# https://adventofcode.com/2026/day/2
# Completed both parts on my own
from collections import Counter


def calculate_distance(instructions):
    waypoints = "roygbv"
    dist = 0
    cur = 0

    for instr in instructions:
        end = waypoints.index(instr)
        if cur < end:
            dist += end - cur
        else:
            dist += 5 - cur + end + 1
        cur = end

    return dist


def rearrange_for_longest_distance(instructions):
    counter = Counter(instructions)
    return (
        "r" * counter["r"]
        + "v" * counter["v"]
        + "b" * counter["b"]
        + "g" * counter["g"]
        + "y" * counter["y"]
        + "o" * counter["o"]
    )


instructions = open("day2.txt", "r").read().strip()

dist = calculate_distance(instructions)
print("Part 1:", dist)

instructions = rearrange_for_longest_distance(instructions)
dist = calculate_distance(instructions)
print("Part 2:", dist)
