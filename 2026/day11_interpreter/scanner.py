from day11_interpreter.tokens import Token, TokenType


class Scanner:
    source = ""
    tokens: list[Token] = []
    start = 0
    current = 0

    keywords = {
        "=": TokenType.EQUAL,
        "+": TokenType.PLUS,
        "-": TokenType.MINUS,
        "if": TokenType.IF,
        ">": TokenType.GREATER_THAN,
        "<": TokenType.LESS_THAN,
    }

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
            case "if":
                self.add_token(TokenType.IF)
            case " ":
                pass
            case "\n":
                self.add_token(TokenType.EOL)
            case _:
                if char.isdigit():
                    self.scan_number()
                elif char.isalpha():
                    self.scan_identifier()

    def advance(self) -> str:
        char = self.source[self.current]
        self.current += 1
        return char

    def add_token(self, kind: TokenType, literal=None) -> None:
        lexeme = self.source[self.start : self.current]
        self.tokens.append(Token(kind, lexeme, literal))

    def peek(self) -> str:
        return "\0" if self.is_at_end() else self.source[self.current]

    def peek_next(self) -> str:
        return (
            "\0"
            if self.current + 1 >= len(self.source)
            else self.source[self.current + 1]
        )

    def scan_identifier(self) -> None:
        while self.peek().isalnum():
            self.advance()

        identifier = self.source[self.start : self.current]
        token_type = (
            self.keywords[identifier]
            if identifier in self.keywords
            else TokenType.IDENTIFIER
        )
        self.add_token(token_type)

    def scan_number(self) -> None:
        while self.peek().isdigit():
            self.advance()

        if self.peek() == "." and self.peek_next().isdigit():
            self.advance()
            while self.peek().isdigit():
                self.advance()

        num = int(self.source[self.start : self.current])
        self.add_token(TokenType.NUMBER, num)
