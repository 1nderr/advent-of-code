# https://adventofcode.com/2026/day/11
# Completed part 1 on my own
from utils.interpreter import Interpreter
from utils.parser import Parser
from utils.scanner import Scanner

source = open("./inputs/day11.txt", "r").read()

scanner = Scanner(source)
tokens = scanner.scan_tokens()

parser = Parser(tokens)
exprs = parser.parse()

interpreter = Interpreter(2026)
print("Part 1:", interpreter.interpret(exprs)["acc"])
