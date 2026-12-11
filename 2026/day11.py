from day11_interpreter.interpreter import Interpreter
from day11_interpreter.parser import Parser
from day11_interpreter.scanner import Scanner

source = open("./inputs/day11.txt", "r").read()

scanner = Scanner(source)
tokens = scanner.scan_tokens()

parser = Parser(tokens)
exprs = parser.parse()

interpreter = Interpreter(2026)
print("Part 1:", interpreter.interpret(exprs)["acc"])
