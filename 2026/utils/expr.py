from __future__ import annotations

from abc import ABC, abstractmethod
from typing import override

from utils.tokens import Token


class ExprVisitor(ABC):
    @abstractmethod
    def visit_binary_expr(self, expr: BinaryExpr) -> int: ...

    @abstractmethod
    def visit_unary_expr(self, expr: UnaryExpr) -> int: ...

    @abstractmethod
    def visit_literal_expr(self, expr: LiteralExpr) -> int: ...

    @abstractmethod
    def visit_acc_expr(self, expr: AccExpr) -> int: ...

    @abstractmethod
    def visit_assignment_expr(self, expr: AssignmentExpr) -> int: ...

    @abstractmethod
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

    @override
    def accept(self, visitor: ExprVisitor) -> int:
        return visitor.visit_binary_expr(self)

    @override
    def __str__(self) -> str:
        return f"{self.left} {self.operator.lexeme} {self.right}"


class IfExpr(Expr):
    branch: Expr
    condition: Expr

    def __init__(self, branch: Expr, condition: Expr) -> None:
        super().__init__()
        self.branch = branch
        self.condition = condition

    @override
    def accept(self, visitor: ExprVisitor) -> int:
        return visitor.visit_if_expr(self)

    @override
    def __str__(self) -> str:
        return f"{self.branch} if {self.condition}"


class UnaryExpr(Expr):
    operator: Token
    right: Expr

    def __init__(self, operator: Token, right: Expr) -> None:
        super().__init__()
        self.operator = operator
        self.right = right

    @override
    def accept(self, visitor: ExprVisitor) -> int:
        return visitor.visit_unary_expr(self)

    @override
    def __str__(self) -> str:
        return f"{self.operator.lexeme}{self.right}"


class LiteralExpr(Expr):
    value: object

    def __init__(self, value: object) -> None:
        super().__init__()
        self.value = value

    @override
    def accept(self, visitor: ExprVisitor) -> int:
        return visitor.visit_literal_expr(self)

    @override
    def __str__(self) -> str:
        return f"{self.value}"


class AccExpr(Expr):
    name: Token

    def __init__(self, name: Token) -> None:
        super().__init__()
        self.name = name

    @override
    def accept(self, visitor: ExprVisitor) -> int:
        return visitor.visit_acc_expr(self)

    @override
    def __str__(self) -> str:
        return f"{self.name.lexeme}"


class AssignmentExpr(Expr):
    name: Token
    value: Expr

    def __init__(self, name: Token, value: Expr) -> None:
        super().__init__()
        self.name = name
        self.value = value

    @override
    def accept(self, visitor: ExprVisitor) -> int:
        return visitor.visit_assignment_expr(self)

    @override
    def __str__(self) -> str:
        return f"{self.name.lexeme} = {self.value}"
