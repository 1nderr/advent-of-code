# https://adventofcode.com/2026/day/1
# Completed both parts on my own
from collections import Counter
from functools import reduce
from operator import mul


def multiply_list(l):
    return reduce(mul, l)


ids_raw = open("day1.txt", "r").read().strip()
ids = [int(id) for id in ids_raw.split("\n")]

counter = Counter(ids)
common = counter.most_common()

top_three = [n[0] for n in common[:3]]
print("Part 1:", multiply_list(top_three))

bot_three = [n[0] for n in common[-3:]]
print("Part 2:", multiply_list(bot_three))
