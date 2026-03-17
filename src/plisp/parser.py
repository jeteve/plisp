from typing import List

from plisp.types import LispList, LispNumber, LispSymbol, LispValue, ParseError


def tokenize(chars: str) -> List[str]:
    """Converts a string of characters into a list of tokens."""
    return chars.replace("(", " ( ").replace(")", " ) ").replace("'", " ' ").split()

def parse(program: str) -> LispValue:
    """Read a Lisp expression from a string."""
    tokens = tokenize(program)
    if not tokens:
        raise ParseError("Unexpected EOF while parsing")
    return read_from_tokens(tokens)

def read_from_tokens(tokens: List[str]) -> LispValue:
    """Read an expression from a sequence of tokens."""
    if len(tokens) == 0:
        raise ParseError("Unexpected EOF while parsing")
    token = tokens.pop(0)
    if token == "(":
        elements = []
        while tokens and tokens[0] != ")":
            elements.append(read_from_tokens(tokens))
        if not tokens:
            raise ParseError("Unexpected EOF while parsing list")
        tokens.pop(0)  # Remove ')'
        return LispList(tuple(elements))
    elif token == "'":
        return LispList((LispSymbol("quote"), read_from_tokens(tokens)))
    elif token == ")":
        raise ParseError("Unexpected )")
    else:
        return parse_atom(token)

def parse_atom(token: str) -> LispValue:
    """Numbers become numbers; every other token is a symbol."""
    try:
        return LispNumber(int(token))
    except ValueError:
        return LispSymbol(token)
