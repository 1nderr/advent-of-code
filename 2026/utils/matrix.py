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

    def __sub__(self, other: object) -> Equation:
        if isinstance(other, Equation):
            result = Equation(self.terms.copy(), self.constant)
            result.constant = self.constant - other.constant

            for term, coeff in other.terms.items():
                result.terms[term] = result.terms.get(term, 0) - coeff
                if result.terms[term] == 0:
                    del result.terms[term]

            return result

        return NotImplemented

    def eliminate(self, pivot: str, pivot_equation: Equation) -> Equation:
        if self is pivot_equation or pivot not in self.terms:
            return self

        scale = self.terms[pivot] / pivot_equation.terms[pivot]
        return self - pivot_equation * scale
