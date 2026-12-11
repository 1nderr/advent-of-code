# https://adventofcode.com/2026/day/7
# Completed part 1 on my own
# Completed part 2 by researching z3 and how to solve a system of linear equations
# in Python. Needed to look at someone else's solution.

# ======== DFS Method ========
# Each direction is a variable computed by a formula. So the directions are essentially
# a set of linear equations where we can go through and solve for each variable. This
# uses a DFS based approach where for each direction: we solve for the variable's location
# by solving for the other variables in the equation. Since we are given a few of the locations
# to start with, we can easily recurse through all the formulas and compute the locations
# as we go. This works for part 1 because the SHOVEL is computed by a set of equations that
# can be solved just by going down the list. This method doesn't work for part 2 because
# part 2 requires us to find the location of X, which cannot be solved for in a single
# pass of the DFS method. Theres also a whole slew of dead-ends, loops, and other annoyances
# that make the DFS approach very annoying to use.


def parse_directions():
    directions = []
    locations = {}

    for direction in open("./inputs/day7.txt", "r").read().strip().split("\n"):
        parts = direction.split()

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


def solve_locations(directions, locations):
    for direction in directions:
        letter = direction[0]
        if letter in locations:
            continue

        locations[letter] = find_location(letter, directions, locations)


directions, locations = parse_directions()
solve_locations(directions, locations)
shovel = locations["SHOVEL"]
print(f"Part 1 (DFS): {shovel[0]},{shovel[1]}")


# ======== Z3 Method ========
# This time, instead of using DFS to solve for whatever variable, we can
# use the z3 library to solve it for us. This library is a systems of
# equations solver. So you build up your equations, and then the solver
# will solve for every variable. Then at the end, you just print out the
# values for the variables you need.

from z3 import Real, Solver


def get_z3_var_names(var):
    return Real(f"{var}_x"), Real(f"{var}_y")


def parse_formulas():
    for direction in open("./inputs/day7.txt", "r").read().strip().split("\n"):
        parts = direction.split()
        x, y = get_z3_var_names(parts[0])

        if "at" in parts:
            coords = parts[3].split(",")
            solver.add(x == int(coords[0]), y == int(coords[1]))

        elif "between" in parts:
            ax, ay = get_z3_var_names(parts[3])
            bx, by = get_z3_var_names(parts[5])
            solver.add(2 * x == ax + bx, 2 * y == ay + by)

        else:
            coords = parts[2].split(",")
            ax, ay = get_z3_var_names(parts[4])
            solver.add(x == int(coords[0]) + ax, y == int(coords[1]) + ay)


solver = Solver()
parse_formulas()
solver.check()
model = solver.model()

shovel = get_z3_var_names("SHOVEL")
x = get_z3_var_names("X")

print("Part 1  (Z3):", f"{model[shovel[0]]},{model[shovel[1]]}")
print("Part 2  (Z3):", f"{model[x[0]]},{model[x[1]]}")
