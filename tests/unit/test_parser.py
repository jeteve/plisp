import pytest

from plisp.parser import parse, read_from_tokens, tokenize
from plisp.types import LispList, LispNumber, LispSymbol, ParseError


def test_tokenize():
    assert tokenize("123") == ["123"]
    assert tokenize("foo") == ["foo"]
    assert tokenize("(+ 1 2)") == ["(", "+", "1", "2", ")"]
    assert tokenize("  (+   1 2 )  ") == ["(", "+", "1", "2", ")"]

def test_parse_atom_number():
    assert parse("123") == LispNumber(123)
    assert parse("-42") == LispNumber(-42)

def test_parse_atom_symbol():
    assert parse("foo") == LispSymbol("foo")
    assert parse("+") == LispSymbol("+")

def test_parse_unexpected_eof():
    with pytest.raises(ParseError, match="Unexpected EOF"):
        parse("")

def test_parse_unbalanced_paren():
    with pytest.raises(ParseError, match=r"Unexpected \)"):
        parse(")")

def test_parse_list():
    program = "(+ 1 2)"
    parsed = parse(program)
    assert isinstance(parsed, LispList)
    assert len(parsed.elements) == 3
    assert parsed.elements[0] == LispSymbol("+")
    assert parsed.elements[1] == LispNumber(1)
    assert parsed.elements[2] == LispNumber(2)

def test_parse_nested_list():
    program = "(* 2 (+ 3 4))"
    parsed = parse(program)
    assert isinstance(parsed, LispList)
    assert len(parsed.elements) == 3
    assert parsed.elements[0] == LispSymbol("*")
    assert parsed.elements[1] == LispNumber(2)
    assert isinstance(parsed.elements[2], LispList)
    assert parsed.elements[2].elements[0] == LispSymbol("+")

def test_parse_unclosed_list():
    with pytest.raises(ParseError, match="Unexpected EOF while parsing list"):
        parse("(+ 1 2")

def test_read_from_tokens_empty():
    with pytest.raises(ParseError, match="Unexpected EOF"):
        read_from_tokens([])
