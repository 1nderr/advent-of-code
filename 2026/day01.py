# https://adventofcode.com/2026/day/1
# Completed both parts on my own
#
# Count up the occurrences of every id. Sort the ids
# by their counts. The three most common ids will be
# at the front and the three least common ids will be
# at the back. Multiplying the elements in each group
# will yield the products we are looking for.

from collections import Counter
from math import prod

ids_raw = open("./inputs/day01.txt", "r").read().strip()
ids = [int(id) for id in ids_raw.split("\n")]

common = Counter[int]().most_common()

top_three = [n[0] for n in common[:3]]
print("Part 1:", prod(top_three))

bot_three = [n[0] for n in common[-3:]]
print("Part 2:", prod(bot_three))
