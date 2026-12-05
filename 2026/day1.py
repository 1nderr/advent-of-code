from collections import Counter
from functools import reduce
from operator import mul


def multiply_list(l):
    return reduce(mul, l)


ids_raw = """
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""
ids = [int(id) for id in ids_raw.strip().split("\n")]


counter = Counter(ids)
common = counter.most_common()

# Part 1
top_three = [n[0] for n in common[:3]]
print("Part 1:", multiply_list(top_three))

# Part 2
bot_three = [n[0] for n in common[-3:]]
print("Part 2:", multiply_list(bot_three))
