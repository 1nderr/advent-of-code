from enum import Enum
from typing import override


class TokenType(Enum):
    ACC = 0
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
    type: TokenType = TokenType.EOF
    lexeme: str = ""
    literal: object = None

    def __init__(self, type: TokenType, lexeme: str, literal: object):
        self.type = type
        self.lexeme = lexeme
        self.literal = literal

    @override
    def __str__(self) -> str:
        return f"{self.type} {self.lexeme.strip()} {self.literal}"
