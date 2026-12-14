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
# this video into code: https://www.youtube.com/watch?v=T2Gtt8WygiU. I made a helper class
# for Equations in utils/matrix.py

from utils.matrix import Equation, Matrix


def parse_directions() -> tuple[Matrix, Matrix]:
    matrix_x: Matrix = []
    matrix_y: Matrix = []

    for direction in open("./inputs/day07.txt", "r").read().strip().split("\n"):
        parts = direction.split()
        term = parts[0]

        if "at" in parts:
            coords = parts[-1].split(",")
            matrix_x.append(Equation({term: 1.0}, float(coords[0])))
            matrix_y.append(Equation({term: 1.0}, float(coords[1])))

        if "between" in parts:
            matrix_x.append(Equation({term: 2.0, parts[3]: -1.0, parts[5]: -1.0}, 0.0))
            matrix_y.append(Equation({term: 2.0, parts[3]: -1.0, parts[5]: -1.0}, 0.0))

        if "from" in parts:
            offset = parts[2].split(",")
            matrix_x.append(Equation({term: 1.0, parts[-1]: -1.0}, float(offset[0])))
            matrix_y.append(Equation({term: 1.0, parts[-1]: -1.0}, float(offset[1])))

    return matrix_x, matrix_y


def eliminate(matrix: Matrix) -> None:
    variables: list[str] = []
    for pivot_equation in matrix:
        for term in pivot_equation.terms:
            if term not in variables:
                variables.append(term)

    used = set[int]()
    for pivot in variables:
        for i, pivot_equation in enumerate(matrix):
            if i in used or pivot not in pivot_equation.terms:
                continue

            for j, equation in enumerate(matrix):
                matrix[j] = equation.eliminate(pivot, pivot_equation)

            used.add(i)


def find_term_in_matrix(name: str, matrix: Matrix) -> float:
    for equation in matrix:
        if name in equation.terms and len(equation.terms) == 1:
            return equation.constant / equation.terms[name]
    return 0.0


shovel: list[float] = []
x: list[float] = []

for matrix in parse_directions():
    eliminate(matrix)
    shovel.append(find_term_in_matrix("SHOVEL", matrix))
    x.append(find_term_in_matrix("X", matrix))

print("Part 1:", f"{int(shovel[0])},{int(shovel[1])}")
print("Part 2:", f"{int(x[0])},{int(x[1])}")
