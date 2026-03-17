import pytest

from plisp.evaluator import evaluate, get_standard_env
from plisp.parser import parse
from plisp.types import EvaluationError, LispFunction, LispList, LispNumber


@pytest.fixture
def env():
    return get_standard_env()

def test_defun_basic(env):
    # (defun square (x) (* x x))
    res = evaluate(parse("(defun square (x) (* x x))"), env)
    assert isinstance(res, LispFunction)
    assert evaluate(parse("(square 4)"), env) == LispNumber(16)

def test_lexical_scoping(env):
    # (defun make-adder (n) (defun adder (x) (+ x n)) adder)
    evaluate(parse("(defun make-adder (n) (defun adder (x) (+ x n)) adder)"), env)
    # Call the returned function directly: ((make-adder 5) 10)
    assert evaluate(parse("((make-adder 5) 10)"), env) == LispNumber(15)

def test_tco_recursion(env):
    # (defun sum-to (n acc) (if (= n 0) acc (sum-to (- n 1) (+ n acc))))
    program = "(defun sum-to (n acc) (if (= n 0) acc (sum-to (- n 1) (+ n acc))))"
    evaluate(parse(program), env)
    # Deep recursion should work if TCO is implemented
    # Python's default recursion limit is usually 1000. 2000 should exceed it.
    assert evaluate(parse("(sum-to 2000 0)"), env) == LispNumber(2001000)

def test_if_special_form(env):
    assert evaluate(parse("(if 1 10 20)"), env) == LispNumber(10)
    assert evaluate(parse("(if 0 10 20)"), env) == LispNumber(20)
    assert evaluate(parse("(if 1 10)"), env) == LispNumber(10)
    assert evaluate(parse("(if 0 10)"), env) == LispList(tuple())

def test_builtin_eq_error(env):
    with pytest.raises(EvaluationError, match="= requires 2 arguments"):
        evaluate(parse("(= 1)"), env)

def test_is_truthy(env):
    from plisp.evaluator import is_truthy
    from plisp.types import LispSymbol
    assert is_truthy(LispNumber(1)) is True
    assert is_truthy(LispNumber(0)) is False
    assert is_truthy(LispList(tuple())) is False
    assert is_truthy(LispNumber(-1)) is True
    assert is_truthy(LispSymbol("t")) is True

def test_defun_error_cases(env):
    with pytest.raises(EvaluationError, match="defun requires at least 4 elements"):
        evaluate(parse("(defun square (x))"), env)
    with pytest.raises(EvaluationError, match="defun name must be a symbol"):
        evaluate(parse("(defun 123 (x) x)"), env)
    with pytest.raises(EvaluationError, match="defun params must be a list"):
        evaluate(parse("(defun square x (* x x))"), env)

def test_if_error_cases(env):
    match_msg = "if requires at least condition and then-branch"
    with pytest.raises(EvaluationError, match=match_msg):
        evaluate(parse("(if 1)"), env)

def test_function_application_error_cases(env):
    evaluate(parse("(defun f (x) x)"), env)
    with pytest.raises(EvaluationError, match="Expected 1 arguments, got 2"):
        evaluate(parse("(f 1 2)"), env)
    with pytest.raises(EvaluationError, match="First element of list must be callable"):
        evaluate(parse("(1 2 3)"), env)

