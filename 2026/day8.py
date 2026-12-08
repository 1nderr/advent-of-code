# https://adventofcode.com/2026/day/8
# Completed part 1 on my own
def parse_parameters():
    parameters = open("day8.txt", "r").read().strip().split("\n")
    seed = parameters[0].split(":")[-1].strip()
    start = int(parameters[1].split(":")[-1].strip())
    length = int(parameters[2].split(":")[-1].strip())
    return seed, start, length


def get_password(seed, start, length):
    password = seed
    n = 0
    while len(password) < start + length:
        chunk = password[n : n * 2 + 1]
        password += chunk[::-1]
        n += 1
    return password


seed, start, length = parse_parameters()
password = get_password(seed, start, length)
print("Part 1:", password[start - 1 : start + length - 1])
