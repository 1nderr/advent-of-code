# https://adventofcode.com/2026/day/4
# Completed part 1 on my own
# Completed part 2 with a small hint about columns
def overlay(a, b):
    for i in range(len(a)):
        if i == len(b):
            break
        if a[i] == "?":
            a[i] = b[i]
        elif b[i] != "?" and a[i] != b[i]:
            return []

    return a


def get_minimum_intructions(barcodes):
    total = 0
    for barcode in barcodes:
        for length in range(1, len(barcode) + 1):
            instructions = list(barcode[:length])
            start = length

            while start < len(barcode):
                chunk = list(barcode[start : start + length])
                start += length
                instructions = overlay(instructions, chunk)

            if len(instructions) > 0:
                total += len(instructions)
                break

    return total


barcodes = open("day4.txt", "r").read().strip().split("\n")
print("Part 1:", get_minimum_intructions(barcodes))
print("Part 2:", get_minimum_intructions(["".join(barcodes)]))
