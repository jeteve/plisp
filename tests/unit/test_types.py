from plisp.types import LispNumber, LispSymbol


def test_lisp_number():
    num = LispNumber(42)
    assert num.value == 42
    assert isinstance(num.value, int)

def test_lisp_symbol():
    sym = LispSymbol("foo")
    assert sym.name == "foo"

def test_lisp_number_equality():
    assert LispNumber(42) == LispNumber(42)
    assert LispNumber(42) != LispNumber(43)
    assert LispNumber(42) != 42

def test_lisp_symbol_equality():
    assert LispSymbol("foo") == LispSymbol("foo")
    assert LispSymbol("foo") != LispSymbol("bar")
    assert LispSymbol("foo") != "foo"
