# https://adventofcode.com/2026/day/7
# Completed part 1 on my own
def get_direction(letter, directions):
    for d in directions:
        if d[0] == letter:
            return d
    return None


def calculate_from(coords, dx, dy):
    return (coords[0] + dx, coords[1] + dy)


def calculate_between(coords1, coords2):
    return (int((coords1[0] + coords2[0]) / 2), int((coords1[1] + coords2[1]) / 2))


def find_location(letter, directions, locations):
    if letter in locations:
        return locations[letter]

    direction = get_direction(letter, directions)
    if not direction:
        return None
    kind = direction[1]

    if kind == "between":
        coords1 = find_location(direction[-2], directions, locations)
        coords2 = find_location(direction[-1], directions, locations)
        if not coords1 or not coords2:
            return None
        locations[letter] = calculate_between(coords1, coords2)
        return locations[letter]
    else:
        coords = find_location(direction[-1], directions, locations)
        if not coords:
            return None
        locations[letter] = calculate_from(coords, direction[2], direction[3])
        return locations[letter]


directions = []
locations = {}

for letter in open("day7.txt", "r").read().strip().split("\n"):
    parts = letter.split()
    if "at" in parts:
        coords = parts[-1].split(",")
        locations[parts[0]] = (int(coords[0]), int(coords[1]))
    elif "between" in parts:
        directions.append((parts[0], "between", parts[3], parts[5]))
    else:
        coords = parts[2].split(",")
        directions.append((parts[0], "from", int(coords[0]), int(coords[1]), parts[-1]))


for direction in directions:
    letter = direction[0]
    if letter in locations:
        continue

    locations[letter] = find_location(letter, directions, locations)

shovel = locations["SHOVEL"]
print(f"Part 1: {shovel[0]},{shovel[1]}")
