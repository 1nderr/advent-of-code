def get_direction(letter, directions):
    for d in directions:
        if d[0] == letter:
            return d
    return None


def calculate_from(coords, dx, dy):
    return (coords[0] + dx, coords[1] + dy)


def calculate_between(coords1, coords2):
    return (int((coords1[0] + coords2[0]) / 2), int((coords1[1] + coords2[1]) / 2))


def parse_directions(directions_raw):
    directions = []
    locations = {}

    for letter in directions_raw.strip().split("\n"):
        parts = letter.split()
        if "at" in parts:
            coords = parts[-1].split(",")
            locations[parts[0]] = (int(coords[0]), int(coords[1]))
        elif "between" in parts:
            directions.append((parts[0], "between", parts[3], parts[5]))
        else:
            coords = parts[2].split(",")
            directions.append(
                (parts[0], "from", int(coords[0]), int(coords[1]), parts[-1])
            )

    return directions, locations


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


directions_raw = """
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
"""

directions, locations = parse_directions(directions_raw)

for direction in directions:
    letter = direction[0]
    if letter in locations:
        continue

    locations[letter] = find_location(letter, directions, locations)

shovel = locations["SHOVEL"]
print(f"{shovel[0]},{shovel[1]}")
