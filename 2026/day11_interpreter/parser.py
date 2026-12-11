from day11_interpreter.expr import (
    AssignmentExpr,
    BinaryExpr,
    Expr,
    IfExpr,
    LiteralExpr,
    UnaryExpr,
    VariableExpr,
)
from day11_interpreter.tokens import Token, TokenType


class Parser:
    tokens: list[Token] = []
    current = 0

    def __init__(self, tokens: list[Token]) -> None:
        self.tokens = tokens

    def parse(self) -> list[Expr]:
        exprs = []
        while not self.is_at_end():
            expr = self.assignment()
            self.advance()
            if expr != None:
                exprs.append(expr)

        return exprs

    def is_at_end(self) -> bool:
        return self.peek().kind == TokenType.EOF

    def peek(self) -> Token:
        return self.tokens[self.current]

    def peek_previous(self) -> Token:
        return self.tokens[self.current - 1]

    def match(self, types: list[TokenType]) -> bool:
        for t in types:
            if self.check(t):
                self.advance()
                return True

        return False

    def check(self, t: TokenType) -> bool:
        return False if self.is_at_end() else self.peek().kind == t

    def advance(self) -> Token:
        if not self.is_at_end():
            self.current += 1
        return self.peek_previous()

    def assignment(self) -> Expr:
        expr = self.ifexpr()

        if self.match([TokenType.EQUAL]):
            value = self.assignment()

            if isinstance(expr, VariableExpr):
                name = expr.name
                return AssignmentExpr(name, value)

        return expr

    def ifexpr(self) -> Expr:
        expr = self.term()

        if self.match([TokenType.IF]):
            condition = self.comparison()
            expr = IfExpr(expr, condition)

        return expr

    def comparison(self) -> Expr:
        expr = self.term()

        while self.match([TokenType.GREATER_THAN, TokenType.LESS_THAN]):
            operator = self.peek_previous()
            right = self.term()
            expr = BinaryExpr(expr, operator, right)

        return expr

    def term(self) -> Expr:
        expr = self.unary()

        while self.match([TokenType.MINUS, TokenType.PLUS]):
            operator = self.peek_previous()
            right = self.unary()
            expr = BinaryExpr(expr, operator, right)

        return expr

    def unary(self) -> Expr:
        while self.match([TokenType.MINUS]):
            operator = self.peek_previous()
            right = self.primary()
            return UnaryExpr(operator, right)

        return self.primary()

    def primary(self) -> Expr:
        if self.match([TokenType.NUMBER]):
            return LiteralExpr(self.peek_previous().literal)
        self.match([TokenType.IDENTIFIER])
        return VariableExpr(self.peek_previous())
