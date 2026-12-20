"""Recursive-descent parser for arithmetic expressions."""

from dataclasses import dataclass

from lexer import Token, tokenize


@dataclass(frozen=True)
class Number:
    value: int | float


@dataclass(frozen=True)
class Unary:
    operator: str
    operand: object


@dataclass(frozen=True)
class Binary:
    operator: str
    left: object
    right: object


class Parser:
    def __init__(self, tokens: list[Token]):
        self.tokens = tokens
        self.index = 0

    @property
    def current(self):
        return self.tokens[self.index]

    def take(self, kind):
        token = self.current
        if token.type == kind:
            self.index += 1
            return token
        return None

    def parse(self):
        if self.current.type == "EOF":
            raise ValueError("Empty expression")
        result = self.expression()
        if self.current.type != "EOF":
            if self.current.type == ")":
                raise ValueError(f"Unmatched ')' at position {self.current.position}")
            raise ValueError(f"Unexpected token {self.current.value!r} at position {self.current.position}")
        return result

    def expression(self):
        node = self.term()
        while self.current.type in ("+", "-"):
            op = self.current.type
            self.index += 1
            node = Binary(op, node, self.term())
        return node

    def term(self):
        node = self.unary()
        while self.current.type in ("*", "/", "%"):
            op = self.current.type
            self.index += 1
            node = Binary(op, node, self.unary())
        return node

    def unary(self):
        if self.take("-"):
            return Unary("-", self.unary())
        if self.take("+"):
            return Unary("+", self.unary())
        return self.power()

    def power(self):
        node = self.primary()
        if self.take("**"):
            node = Binary("**", node, self.unary())
        return node

    def primary(self):
        token = self.take("NUMBER")
        if token:
            return Number(token.value)
        if self.take("("):
            if self.current.type == ")":
                raise ValueError(f"Empty parentheses at position {self.current.position}")
            node = self.expression()
            if not self.take(")"):
                raise ValueError(f"Unbalanced parentheses: expected ')' at position {self.current.position}")
            return node
        if self.current.type == "EOF":
            raise ValueError("Expected a number or '('; expression ends unexpectedly")
        raise ValueError(f"Expected a number or '(' at position {self.current.position}")


def parse(source: str):
    return Parser(tokenize(source)).parse()
