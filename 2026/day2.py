# https://adventofcode.com/2026/day/2
# Completed both parts on my own
from collections import Counter

COLORS = "roygbv"


def calculate_distance(instructions):
    dist = 0
    cur = 0

    for instr in instructions:
        end = COLORS.index(instr)
        if cur < end:
            dist += end - cur
        else:
            dist += 6 - cur + end
        cur = end

    return dist


def rearrange_for_longest_distance(instructions):
    counter = Counter(instructions)
    colors_by_distance = COLORS[0] + str(COLORS[:0:-1])  # rvbgyo
    return "".join([color * counter[color] for color in colors_by_distance])


instructions = open("day2.txt", "r").read().strip()

dist = calculate_distance(instructions)
print("Part 1:", dist)

instructions = rearrange_for_longest_distance(instructions)
dist = calculate_distance(instructions)
print("Part 2:", dist)
