from day11_interpreter.expr import (
    AssignmentExpr,
    BinaryExpr,
    Expr,
    ExprVisitor,
    IfExpr,
    LiteralExpr,
    UnaryExpr,
    VariableExpr,
)
from day11_interpreter.tokens import TokenType


class Interpreter(ExprVisitor):
    vars: dict[str, int] = {}

    def __init__(self, acc) -> None:
        self.vars["acc"] = acc

    def interpret(self, exprs: list[Expr]):
        for expr in exprs:
            self.evaluate(expr)
        return self.vars

    def evaluate(self, expr: Expr) -> int:
        return expr.accept(self)

    def visit_assignment_expr(self, expr: AssignmentExpr) -> int:
        value = self.evaluate(expr.value)
        if not value:
            return 0
        self.vars[expr.name.lexeme] = value
        return int(value)

    def visit_if_expr(self, expr: IfExpr) -> int:
        condition = self.evaluate(expr.condition)
        if condition:
            return self.evaluate(expr.branch)
        return 0

    def visit_binary_expr(self, expr: BinaryExpr) -> int:
        left = self.evaluate(expr.left)
        right = self.evaluate(expr.right)

        match expr.operator.kind:
            case TokenType.MINUS:
                return int(left) - int(right)
            case TokenType.PLUS:
                return int(left) + int(right)
            case TokenType.GREATER_THAN:
                return int(left) > int(right)
            case TokenType.LESS_THAN:
                return int(left) < int(right)

        return 0

    def visit_unary_expr(self, expr: UnaryExpr) -> int:
        right = self.evaluate(expr.right)
        return -int(right)

    def visit_variable_expr(self, expr: VariableExpr) -> int:
        return self.vars[expr.name.lexeme]

    def visit_literal_expr(self, expr: LiteralExpr) -> int:
        return expr.value
