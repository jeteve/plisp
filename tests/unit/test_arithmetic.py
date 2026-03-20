import pytest

from plisp.evaluator import evaluate, get_standard_env
from plisp.parser import parse
from plisp.types import (
    EvaluationError,
    LispList,
    LispNumber,
    LispSymbol,
    LispValue,
)


@pytest.fixture
def env():
    e = get_standard_env()
    e.define("a", LispSymbol("a")) # 'a' evaluates to a symbol (not a number)
    return e

def test_basic_addition(env):
    assert evaluate(parse("(+ 1 2)"), env) == LispNumber(3)

def test_basic_subtraction(env):
    assert evaluate(parse("(- 10 3)"), env) == LispNumber(7)
    assert evaluate(parse("(- 10)"), env) == LispNumber(-10)

def test_basic_multiplication(env):
    assert evaluate(parse("(* 2 3 4)"), env) == LispNumber(24)

def test_basic_division(env):
    assert evaluate(parse("(/ 10 2)"), env) == LispNumber(5)
    assert evaluate(parse("(/ 10)"), env) == LispNumber(0) # 1 // 10 = 0

def test_basic_comparison(env):
    assert evaluate(parse("(< 1 2)"), env) == LispNumber(1)
    assert evaluate(parse("(< 2 2)"), env) == LispNumber(0)
    assert evaluate(parse("(< 3 2)"), env) == LispNumber(0)
    assert evaluate(parse("(> 2 1)"), env) == LispNumber(1)
    assert evaluate(parse("(> 2 2)"), env) == LispNumber(0)
    assert evaluate(parse("(> 1 2)"), env) == LispNumber(0)

def test_nested_arithmetic(env):
    assert evaluate(parse("(* 2 (+ 3 4))"), env) == LispNumber(14)
    assert evaluate(parse("(+ (* 2 3) (* 4 5))"), env) == LispNumber(26)

def test_empty_list(env):
    # Empty list evaluates to itself
    assert evaluate(parse("()"), env) == LispList(tuple())

def test_first_element_not_callable(env):
    with pytest.raises(EvaluationError, match="First element of list must be callable"):
        evaluate(parse("(1 2 3)"), env)

def test_unknown_type(env):
    class UnknownType(LispValue):
        pass
    with pytest.raises(EvaluationError, match="Unknown expression type"):
        evaluate(UnknownType(), env)

def test_builtin_error_cases(env):
    # +
    with pytest.raises(EvaluationError, match=r"\+ requires numbers"):
        evaluate(parse("(+ 1 a)"), env)
    
    # -
    with pytest.raises(EvaluationError, match=r"- requires at least 1 argument"):
        evaluate(parse("(-)"), env)
    with pytest.raises(EvaluationError, match=r"- requires numbers"):
        evaluate(parse("(- a)"), env)
    with pytest.raises(EvaluationError, match=r"- requires numbers"):
        evaluate(parse("(- 1 a)"), env)
    with pytest.raises(EvaluationError, match=r"- requires numbers"):
        evaluate(parse("(- a 1)"), env)

    # *
    with pytest.raises(EvaluationError, match=r"\* requires numbers"):
        evaluate(parse("(* 1 a)"), env)

    # /
    with pytest.raises(EvaluationError, match=r"/ requires at least 1 argument"):
        evaluate(parse("(/)"), env)
    with pytest.raises(EvaluationError, match=r"/ requires numbers"):
        evaluate(parse("(/ a)"), env)
    with pytest.raises(EvaluationError, match=r"/ requires numbers"):
        evaluate(parse("(/ 10 a)"), env)

    # <
    with pytest.raises(EvaluationError, match=r"< requires 2 arguments"):
        evaluate(parse("(< 1)"), env)
    with pytest.raises(EvaluationError, match=r"< requires numbers"):
        evaluate(parse("(< 1 a)"), env)

    # >
    with pytest.raises(EvaluationError, match=r"> requires 2 arguments"):
        evaluate(parse("(> 1)"), env)
    with pytest.raises(EvaluationError, match=r"> requires numbers"):
        evaluate(parse("(> 1 a)"), env)
