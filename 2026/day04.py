# https://adventofcode.com/2026/day/4
# Completed part 1 on my own
# Completed part 2 with a small hint about columns
#
# For this problem, we are trying to find the smallest repeatable
# pattern that can recreate the barcode. If we want to verify
# that a pattern of length 3 would work, then we can split
# the barcode into groups of 3:
#
# Barcode: o??v???y
#
# o ? ?
# v ? ?
# ? y
#
# We can take each of these parts and overlay them. If we can
# successfully overlay all of the parts without any collisions,
# then we have found the length of the minimum repeatable pattern.
# In this case, column 1 collides, so 3 is not the answer. But if we
# split it into groups of 5:
#
# o ? ? v ?
# ? ? y
#
# Overlaying these groups results in no collisions, so 5 is the minimum
# pattern that can build the barcode.
#
# In part 1, we run this algorithm on a list of barcodes, summing the
# length of each barcode's minimum pattern and return resulting the total.
#
# In part 2, we combine all of the barcodes into a single mega-barcode
# and then find the minimum pattern of the mega-barcode.


def overlay(a: list[str], b: list[str]) -> list[str]:
    for i in range(len(a)):
        if i == len(b):
            break
        if a[i] == "?":
            a[i] = b[i]
        elif b[i] != "?" and a[i] != b[i]:
            return []

    return a


def get_minimum_repeatable_pattern(barcode: str) -> int:
    for length in range(1, len(barcode) + 1):
        pattern = list(barcode[:length])
        start = length

        while start < len(barcode):
            chunk = list(barcode[start : start + length])
            start += length
            pattern = overlay(pattern, chunk)

        if len(pattern) > 0:
            return len(pattern)

    return len(barcode)


barcodes = open("./inputs/day04.txt", "r").read().strip().split("\n")
print("Part 1:", sum([get_minimum_repeatable_pattern(barcode) for barcode in barcodes]))
print("Part 2:", get_minimum_repeatable_pattern("".join(barcodes)))
