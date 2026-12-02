from collections import Counter
from functools import reduce
from operator import mul

from input import ids


def multiply_list(l):
    return reduce(mul, l)


# First approach
def count_and_sort(ids):
    counts = {}

    for id in ids:
        if id in counts:
            counts[id] += 1
        else:
            counts[id] = 1

    counts = {
        k: v for k, v in reversed(sorted(counts.items(), key=lambda item: item[1]))
    }
    count_keys = list(counts.keys())
    top_three = count_keys[:3]
    bot_three = count_keys[-3:]
    print(top_three, multiply_list(top_three))
    print(bot_three, multiply_list(bot_three))


def counter(ids):
    counter = Counter(ids)
    common = counter.most_common()
    top_three = [n[0] for n in common[:3]]
    bot_three = [n[0] for n in common[-3:]]
    print(top_three, multiply_list(top_three))
    print(bot_three, multiply_list(bot_three))


counter(ids)
