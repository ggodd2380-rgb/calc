"""Tokenizer for arithmetic expressions."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Token:
    type: str
    value: object
    position: int


def tokenize(source: str) -> list[Token]:
    tokens = []
    i = 0
    while i < len(source):
        ch = source[i]
        if ch.isspace():
            i += 1
            continue
        if ch.isdigit() or (ch == "." and i + 1 < len(source) and source[i + 1].isdigit()):
            start = i
            dots = 0
            while i < len(source) and (source[i].isdigit() or source[i] == "."):
                dots += source[i] == "."
                if dots > 1:
                    raise ValueError(f"Invalid number at position {start}")
                i += 1
            spelling = source[start:i]
            value = float(spelling) if "." in spelling else int(spelling)
            tokens.append(Token("NUMBER", value, start))
            continue
        if ch == "*" and i + 1 < len(source) and source[i + 1] == "*":
            tokens.append(Token("**", "**", i))
            i += 2
            continue
        if ch in "+-*/%()":
            tokens.append(Token(ch, ch, i))
            i += 1
            continue
        raise ValueError(f"Unknown character {ch!r} at position {i}")
    tokens.append(Token("EOF", None, len(source)))
    return tokens
