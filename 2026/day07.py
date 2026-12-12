# https://adventofcode.com/2026/day/7
# Completed part 1 on my own originally using DFS.
# Completed part 2 by learning how to solve a system of linear equations in Python.
# I removed my DFS implementation and I was able to get 80% of a system solver going
# but I needed to look at examples for some smaller details someone else's solution.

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

# ======== System of Equations Method ========
# So you build up your equations with the variables on the left side and the constant on
# the right side. Then you implement Gaussian Elimination. This is done by iterating over
# all of the variables, picking a pivot, and then subtracting the pivot equation from all
# of the equations. Do this enough times, and you will eliminate coefficients from some of
# the equations and be left solved systems of equations. I basically turned the method from
# this video into code: https://www.youtube.com/watch?v=T2Gtt8WygiU


def parse_directions():
    matrix_x = []
    matrix_y = []

    for direction in open("./inputs/day7.txt", "r").read().strip().split("\n"):
        parts = direction.split()
        term = parts[0]

        if "at" in parts:
            coords = parts[-1].split(",")
            matrix_x.append([[term, 1.0], float(coords[0])])
            matrix_y.append([[term, 1.0], float(coords[1])])

        if "between" in parts:
            matrix_x.append([[term, 2.0], [parts[3], -1.0], [parts[5], -1], 0.0])
            matrix_y.append([[term, 2.0], [parts[3], -1.0], [parts[5], -1], 0.0])

        if "from" in parts:
            offset = parts[2].split(",")
            matrix_x.append([[term, 1.0], [parts[-1], -1.0], float(offset[0])])
            matrix_y.append([[term, 1.0], [parts[-1], -1.0], float(offset[1])])

    return matrix_x, matrix_y


def subtract_pivot(x, y, matrix):
    pivot_equation = matrix[x]
    pivot = pivot_equation[y]
    constant = pivot_equation[-1]
    eliminated = False

    for i, equation in enumerate(matrix):
        if equation is pivot_equation:
            continue

        updated = False
        scale = 1

        for j, term in enumerate(equation):
            if isinstance(term, float):
                if updated:
                    matrix[i][j] -= scale * constant
                break

            if term[0] != pivot[0]:
                continue

            if not updated:
                scale = term[1] / pivot[1]

            term[1] -= scale * pivot[1]
            updated = True

        eq = equation.copy()
        for term in eq:
            if isinstance(term, float):
                continue
            if term[1] != 0:
                continue
            index = find_term_in_equation(term, equation)
            if index != -1:
                del equation[index]

        if updated:
            for p in pivot_equation:
                if isinstance(p, float) or p[0] == pivot[0]:
                    continue

                index = find_term_in_equation(p, equation)
                if index == -1:
                    equation.insert(0, [p[0], -1 * scale * p[1]])
                else:
                    equation[index][1] -= scale * p[1]
            eliminated = True
    return eliminated


def scale_equation(scale, x, matrix):
    equation = matrix[x]
    for i, term in enumerate(equation):
        if isinstance(term, float):
            equation[i] *= scale
            continue
        equation[i][1] *= scale


def find_term_in_equation(term, equation):
    if isinstance(term, float):
        return -1

    for i, t in enumerate(equation):
        if isinstance(t, float):
            continue

        if t[0] == term[0]:
            return i
    return -1


def find_term_in_matrix(name, matrix):
    for equation in matrix:
        for term in equation:
            if isinstance(term, float):
                continue
            if name == term[0]:
                return (name, equation[-1])
    return ("NOT FOUND", 0)


shovel = []
x = []

for matrix in parse_directions():
    variables = []
    for equation in matrix:
        for term in equation:
            if not isinstance(term, float) and term[0] not in variables:
                variables.append(term[0])

    used = set()
    for var in variables:
        for i, equation in enumerate(matrix):
            if id(equation) in used:
                continue
            y = find_term_in_equation([var], equation)
            if y == -1 or abs(equation[y][1]) == 0:
                continue

            used.add(id(equation))
            scale_equation(1 / equation[y][1], i, matrix)  # pivot coefficient becomes 1
            subtract_pivot(i, y, matrix)
            break

    shovel.append(find_term_in_matrix("SHOVEL", matrix)[1])
    x.append(find_term_in_matrix("X", matrix)[1])

print("Part 1:", f"{int(shovel[0])},{int(shovel[1])}")
print("Part 2:", f"{int(x[0])},{int(x[1])}")
