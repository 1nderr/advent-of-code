from utils.tokens import Token, TokenType


class Scanner:
    source: str = ""
    tokens: list[Token] = []
    start: int = 0
    current: int = 0

    def __init__(self, source: str) -> None:
        self.source = source

    def scan_tokens(self) -> list[Token]:
        while not self.is_at_end():
            self.start = self.current
            self.scan_token()

        self.tokens.append(Token(TokenType.EOF, "", None))
        return self.tokens

    def is_at_end(self) -> bool:
        return self.current >= len(self.source)

    def scan_token(self) -> None:
        char = self.advance()
        match char:
            case "+":
                self.add_token(TokenType.PLUS)
            case "-":
                self.add_token(TokenType.MINUS)
            case ">":
                self.add_token(TokenType.GREATER_THAN)
            case "<":
                self.add_token(TokenType.LESS_THAN)
            case "=":
                self.add_token(TokenType.EQUAL)
            case " ":
                pass
            case "\n":
                self.add_token(TokenType.EOL)
            case "a":
                self.scan_acc()
            case "i":
                self.scan_if()
            case _:
                self.scan_number()

    def advance(self) -> str:
        char = self.source[self.current]
        self.current += 1
        return char

    def add_token(self, type: TokenType, literal: object = None) -> None:
        lexeme = self.source[self.start : self.current]
        self.tokens.append(Token(type, lexeme, literal))

    def peek(self) -> str:
        return "\0" if self.is_at_end() else self.source[self.current]

    def scan_acc(self) -> None:
        while self.peek().isalpha():
            _ = self.advance()
        self.add_token(TokenType.ACC)

    def scan_if(self) -> None:
        while self.peek().isalpha():
            _ = self.advance()
        self.add_token(TokenType.IF)

    def scan_number(self) -> None:
        while self.peek().isdigit():
            _ = self.advance()

        num = int(self.source[self.start : self.current])
        self.add_token(TokenType.NUMBER, num)
