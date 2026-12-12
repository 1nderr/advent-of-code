from typing import override

from utils.expr import (
    AccExpr,
    AssignmentExpr,
    BinaryExpr,
    Expr,
    ExprVisitor,
    IfExpr,
    LiteralExpr,
    UnaryExpr,
)
from utils.tokens import TokenType


class Interpreter(ExprVisitor):
    acc: int = 0

    def __init__(self, acc: int) -> None:
        self.acc = acc

    def interpret(self, exprs: list[Expr]) -> int:
        for expr in exprs:
            _ = self.evaluate(expr)
        return self.acc

    def evaluate(self, expr: Expr) -> int:
        return expr.accept(self)

    @override
    def visit_assignment_expr(self, expr: AssignmentExpr) -> int:
        value = self.evaluate(expr.value)
        if not value:
            return 0
        self.acc = value
        return int(value)

    @override
    def visit_if_expr(self, expr: IfExpr) -> int:
        condition = self.evaluate(expr.condition)
        if condition:
            return self.evaluate(expr.branch)
        return 0

    @override
    def visit_binary_expr(self, expr: BinaryExpr) -> int:
        left = self.evaluate(expr.left)
        right = self.evaluate(expr.right)

        match expr.operator.type:
            case TokenType.MINUS:
                return int(left) - int(right)
            case TokenType.PLUS:
                return int(left) + int(right)
            case TokenType.GREATER_THAN:
                return int(left) > int(right)
            case TokenType.LESS_THAN:
                return int(left) < int(right)
            case _:
                pass

        return 0

    @override
    def visit_unary_expr(self, expr: UnaryExpr) -> int:
        right = self.evaluate(expr.right)
        return -int(right)

    @override
    def visit_acc_expr(self, expr: AccExpr) -> int:
        return self.acc

    @override
    def visit_literal_expr(self, expr: LiteralExpr) -> int:
        return expr.value
