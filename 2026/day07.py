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

from dataclasses import dataclass

type Matrix = list[Equation]


@dataclass
class Equation:
    terms: dict[str, float]
    constant: float

    def __mul__(self, value: object) -> Equation:
        if isinstance(value, (int, float)):
            return Equation(
                {term: coeff * value for term, coeff in self.terms.items()},
                self.constant * value,
            )
        return NotImplemented

    def __rmul__(self, value: object) -> Equation:
        return self.__mul__(value)

    def __truediv__(self, value: object) -> Equation:
        if isinstance(value, (int, float)):
            return Equation(
                {term: coeff / value for term, coeff in self.terms.items()},
                self.constant / value,
            )
        return NotImplemented

    # TODO: __sub__
    # TODO: __eliminate__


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


def subtract_pivot(pivot_equation: Equation, pivot: str, matrix: Matrix):
    pivot_coeff = pivot_equation.terms[pivot]

    for equation in matrix:
        if equation is pivot_equation:
            continue

        is_equation_updated = False
        scale = 1

        for term, coeff in equation.terms.items():
            if term != pivot:
                continue

            scale = scale if is_equation_updated else coeff / pivot_coeff
            equation.terms[term] -= scale * pivot_coeff
            is_equation_updated = True

        if not is_equation_updated:
            continue

        equation.constant -= scale * pivot_equation.constant

        for term, coeff in pivot_equation.terms.items():
            if term == pivot:
                continue

            if term not in equation.terms:
                equation.terms[term] = -1 * scale * coeff
            else:
                equation.terms[term] -= scale * coeff

        for term, coeff in equation.terms.copy().items():
            if coeff == 0:
                del equation.terms[term]


def eliminate(matrix: Matrix) -> None:
    variables: list[str] = []
    for equation in matrix:
        for term in equation.terms:
            if term not in variables:
                variables.append(term)

    used = set[int]()
    for var in variables:
        for i, equation in enumerate(matrix):
            if (
                id(equation) in used
                or var not in equation.terms
                or equation.terms[var] == 0
            ):
                continue

            matrix[i] /= equation.terms[var]
            subtract_pivot(matrix[i], var, matrix)
            used.add(id(matrix[i]))


def find_term_in_matrix(name: str, matrix: Matrix) -> float:
    for equation in matrix:
        if name in equation.terms and len(equation.terms) == 1:
            return equation.constant
    return 0.0


shovel: list[float] = []
x: list[float] = []

for matrix in parse_directions():
    eliminate(matrix)
    shovel.append(find_term_in_matrix("SHOVEL", matrix))
    x.append(find_term_in_matrix("X", matrix))

print("Part 1:", f"{int(shovel[0])},{int(shovel[1])}")
print("Part 2:", f"{int(x[0])},{int(x[1])}")
