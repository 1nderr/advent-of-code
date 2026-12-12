# https://adventofcode.com/2026/day/2
# Completed both parts on my own
#
# You can find the distance to the next position in the sequence
# by treating "roygbv" as a running track. If your current position
# is behind the destination, then the distance is just how far it
# takes to go to the destination.
#
# r o y g b v
#   C     D
# distance = 3
#
# If the your current position is ahead of the destination, then the
# distance is how far it takes to go to the start of the track and
# then how far it takes to go from the start to the destination.
#
# r o y g b v
#     D   C
# distance = 4
#
# Knowing this, we just have to loop through the instructions and keep
# track of the current position. Then each instruction functions as a
# destination on the track and we just keep a running tally of the distance
# to go from position to position. That gives us the total distance we
# will go by following the instructions.
#
# One edge case to keep in mind comes from the rules of the problem. If
# the destination is equal to the current position, you have to do a
# full loop to the destination. You do not stay in place.
#
# To rearrange the instructions to always yield the longest distance,
# you can sort the instructions by how far away they are from the start
# of the track. We always start on "r". According to the rules, if the
# destination is equal to your current position, then you do a full loop.
# This means that we must sort all of the "r" instructions first because
# that will have us travel the furthest if we start at "r". After this,
# we can sort the rest of the colors in reverse order. So the sorting is
# always "rvbgyo".

from collections import Counter

COLORS = "roygbv"


def calculate_distance(instructions: str) -> int:
    distance = 0
    current = 0

    for color in instructions:
        destination = COLORS.index(color)
        if current < destination:
            distance += destination - current
        else:
            distance += 6 - current + destination
        current = destination

    return distance


def rearrange_for_longest_distance(instructions: str) -> str:
    counter = Counter(instructions)
    colors_by_distance = COLORS[0] + COLORS[:0:-1]
    return "".join([color * counter[color] for color in colors_by_distance])


instructions = open("./inputs/day02.txt", "r").read().strip()

distance = calculate_distance(instructions)
print("Part 1:", distance)

instructions = rearrange_for_longest_distance(instructions)
distance = calculate_distance(instructions)
print("Part 2:", distance)
