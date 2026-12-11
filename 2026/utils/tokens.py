from enum import Enum


class TokenType(Enum):
    IDENTIFIER = 1
    EQUAL = 2
    PLUS = 3
    MINUS = 4
    NUMBER = 5
    IF = 6
    GREATER_THAN = 6
    LESS_THAN = 7
    EOL = 8
    EOF = 9


class Token:
    kind: TokenType = TokenType.EOF
    lexeme = ""
    literal = None
    line = -1

    def __init__(self, kind: TokenType, lexeme: str, literal: object):
        self.kind = kind
        self.lexeme = lexeme
        self.literal = literal

    def __str__(self) -> str:
        return f"{self.kind} {self.lexeme.strip()} {self.literal}"
