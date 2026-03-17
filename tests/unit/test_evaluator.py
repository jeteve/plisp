import pytest

from plisp.env import Environment
from plisp.evaluator import evaluate
from plisp.types import EvaluationError, LispNumber, LispSymbol


def test_evaluate_number():
    env = Environment()
    num = LispNumber(42)
    assert evaluate(num, env) == num

def test_evaluate_symbol_found():
    env = Environment()
    env.define("x", LispNumber(10))
    sym = LispSymbol("x")
    assert evaluate(sym, env) == LispNumber(10)

def test_evaluate_symbol_not_found():
    env = Environment()
    sym = LispSymbol("x")
    with pytest.raises(EvaluationError, match="Symbol lookup failed: x"):
        evaluate(sym, env)

def test_evaluate_unknown_type():
    env = Environment()
    with pytest.raises(EvaluationError, match="Unknown expression type"):
        evaluate(object(), env)
