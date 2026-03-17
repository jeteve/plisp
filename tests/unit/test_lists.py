import pytest

from plisp.evaluator import evaluate, get_standard_env
from plisp.parser import parse
from plisp.types import EvaluationError, LispList, LispNumber, LispSymbol


@pytest.fixture
def env():
    return get_standard_env()

def test_quote_special_form(env):
    expected_list = LispList(
        (LispNumber(1), LispNumber(2), LispNumber(3))
    )
    assert evaluate(parse("(quote (1 2 3))"), env) == expected_list
    assert evaluate(parse("(quote a)"), env) == LispSymbol("a")
    expected_nested = LispList(
        (LispSymbol("+"), LispNumber(1), LispNumber(2))
    )
    assert evaluate(parse("(quote (+ 1 2))"), env) == expected_nested
    with pytest.raises(EvaluationError, match="quote requires exactly one argument"):
        evaluate(parse("(quote 1 2)"), env)
    with pytest.raises(EvaluationError, match="quote requires exactly one argument"):
        evaluate(parse("(quote)"), env)

def test_car(env):
    assert evaluate(parse("(car '(1 2 3))"), env) == LispNumber(1)
    assert evaluate(parse("(car '((1) 2 3))"), env) == LispList((LispNumber(1),))
    with pytest.raises(EvaluationError, match="car requires exactly 1 argument"):
        evaluate(parse("(car)"), env)
    with pytest.raises(EvaluationError, match="car requires exactly 1 argument"):
        evaluate(parse("(car '(1) '(2))"), env)
    with pytest.raises(EvaluationError, match="car requires a list"):
        evaluate(parse("(car 1)"), env)
    match_msg = "car of empty list"
    with pytest.raises(EvaluationError, match=match_msg):
        # or IndexError/TypeError for empty list
        evaluate(parse("(car '())"), env)

def test_cdr(env):
    expected_cdr = LispList((LispNumber(2), LispNumber(3)))
    assert evaluate(parse("(cdr '(1 2 3))"), env) == expected_cdr
    assert evaluate(parse("(cdr '(1))"), env) == LispList(tuple())
    with pytest.raises(EvaluationError, match="cdr requires exactly 1 argument"):
        evaluate(parse("(cdr)"), env)
    with pytest.raises(EvaluationError, match="cdr requires exactly 1 argument"):
        evaluate(parse("(cdr '(1) '(2))"), env)
    with pytest.raises(EvaluationError, match="cdr requires a list"):
        evaluate(parse("(cdr 1)"), env)
    with pytest.raises(EvaluationError, match="cdr of empty list"):
        evaluate(parse("(cdr '())"), env)

def test_cons(env):
    expected_cons = LispList(
        (LispNumber(1), LispNumber(2), LispNumber(3))
    )
    assert evaluate(parse("(cons 1 '(2 3))"), env) == expected_cons
    assert evaluate(parse("(cons 1 '())"), env) == LispList((LispNumber(1),))
    expected_nested_cons = LispList(
        (LispList((LispNumber(1),)), LispNumber(2))
    )
    assert evaluate(parse("(cons '(1) '(2))"), env) == expected_nested_cons
    with pytest.raises(EvaluationError, match="cons requires exactly 2 arguments"):
        evaluate(parse("(cons 1)"), env)
    with pytest.raises(EvaluationError, match="cons requires exactly 2 arguments"):
        evaluate(parse("(cons 1 '(2) 3)"), env)
    with pytest.raises(EvaluationError, match="cons second argument must be a list"):
        evaluate(parse("(cons 1 2)"), env)


def test_list_builtin(env):
    expected_list = LispList(
        (LispNumber(1), LispNumber(2), LispNumber(3))
    )
    assert evaluate(parse("(list 1 2 3)"), env) == expected_list
    assert evaluate(parse("(list)"), env) == LispList(tuple())
    expected_nested = LispList(
        (LispNumber(1), LispList((LispNumber(2), LispNumber(3))))
    )
    assert evaluate(parse("(list 1 (list 2 3))"), env) == expected_nested

def test_nested_list_manipulation(env):
    program = "(car (cdr '(1 2 3)))"
    assert evaluate(parse(program), env) == LispNumber(2)
    
    program = "(cons 0 (list 1 2))"
    expected_res = LispList(
        (LispNumber(0), LispNumber(1), LispNumber(2))
    )
    assert evaluate(parse(program), env) == expected_res
