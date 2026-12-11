from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any

from day11_interpreter.tokens import Token


class ExprVisitor(ABC):
    @abstractmethod
    def visit_binary_expr(self, expr: BinaryExpr) -> int: ...
    def visit_unary_expr(self, expr: UnaryExpr) -> int: ...
    def visit_literal_expr(self, expr: LiteralExpr) -> int: ...
    def visit_variable_expr(self, expr: VariableExpr) -> int: ...
    def visit_assignment_expr(self, expr: AssignmentExpr) -> int: ...
    def visit_if_expr(self, expr: IfExpr) -> int: ...


class Expr(ABC):
    @abstractmethod
    def accept(self, visitor: ExprVisitor) -> int: ...


class BinaryExpr(Expr):
    left: Expr
    operator: Token
    right: Expr

    def __init__(self, left: Expr, operator: Token, right: Expr) -> None:
        super().__init__()
        self.left = left
        self.operator = operator
        self.right = right

    def accept(self, visitor: ExprVisitor) -> int:
        return visitor.visit_binary_expr(self)

    def __str__(self) -> str:
        return f"{self.left} {self.operator.lexeme} {self.right}"


class IfExpr(Expr):
    branch: Expr
    condition: Expr

    def __init__(self, branch: Expr, condition: Expr) -> None:
        super().__init__()
        self.branch = branch
        self.condition = condition

    def accept(self, visitor: ExprVisitor) -> int:
        return visitor.visit_if_expr(self)

    def __str__(self) -> str:
        return f"{self.branch} if {self.condition}"


class UnaryExpr(Expr):
    operator: Token
    right: Expr

    def __init__(self, operator: Token, right: Expr) -> None:
        super().__init__()
        self.operator = operator
        self.right = right

    def accept(self, visitor: ExprVisitor) -> int:
        return visitor.visit_unary_expr(self)

    def __str__(self) -> str:
        return f"{self.operator.lexeme}{self.right}"


class LiteralExpr(Expr):
    value: Any

    def __init__(self, value: Any) -> None:
        super().__init__()
        self.value = value

    def accept(self, visitor: ExprVisitor) -> int:
        return visitor.visit_literal_expr(self)

    def __str__(self) -> str:
        return f"{self.value}"


class VariableExpr(Expr):
    name: Token

    def __init__(self, name: Token) -> None:
        super().__init__()
        self.name = name

    def accept(self, visitor: ExprVisitor) -> int:
        return visitor.visit_variable_expr(self)

    def __str__(self) -> str:
        return f"{self.name.lexeme}"


class AssignmentExpr(Expr):
    name: Token
    value: Expr

    def __init__(
        self, name: Token, value: Expr, condition: BinaryExpr | None = None
    ) -> None:
        super().__init__()
        self.name = name
        self.value = value

    def accept(self, visitor: ExprVisitor) -> int:
        return visitor.visit_assignment_expr(self)

    def __str__(self) -> str:
        return f"{self.name.lexeme} = {self.value}"
