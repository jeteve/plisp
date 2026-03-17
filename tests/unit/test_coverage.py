import pytest

from plisp.evaluator import evaluate, get_standard_env, run
from plisp.parser import parse
from plisp.types import EvaluationError, LispCallable, LispNumber


def test_evaluate_unexpected_error():
    # To trigger lines 24-30 in evaluator.py, we need _evaluate_step to raise errors.
    from unittest.mock import patch

    from plisp.env import Environment
    env = Environment()
    with patch("plisp.evaluator._evaluate_step") as mock_step:
        # Trigger 'except Exception' (lines 26-30)
        mock_step.side_effect = RuntimeError("Unexpected failure")
        match_msg = "Unexpected error during evaluation: Unexpected failure"
        with pytest.raises(EvaluationError, match=match_msg):
            evaluate(LispNumber(1), env)
        
        # Trigger 'except EvaluationError' (lines 24-25)
        mock_step.side_effect = EvaluationError("Normal evaluation error")
        with pytest.raises(EvaluationError, match="Normal evaluation error"):
            evaluate(LispNumber(1), env)

def test_defun_parameter_not_symbol():
    env = get_standard_env()
    # (defun f (1) 1)
    match_msg = "defun parameter must be a symbol, got LispNumber"
    with pytest.raises(EvaluationError, match=match_msg):
        evaluate(parse("(defun f (1) 1)"), env)

def test_defmacro_parameter_not_symbol():
    env = get_standard_env()
    # (defmacro m (1) 1)
    match_msg = "defmacro parameter must be a symbol, got LispNumber"
    with pytest.raises(EvaluationError, match=match_msg):
        evaluate(parse("(defmacro m (1) 1)"), env)

def test_builtin_unexpected_error():
    env = get_standard_env()
    def failing_fn(*args):
        raise RuntimeError("Builtin failed")
    
    env.define("fail", LispCallable(failing_fn))
    match_msg = "Error calling builtin function: Builtin failed"
    with pytest.raises(EvaluationError, match=match_msg):
        evaluate(parse("(fail)"), env)

def test_division_by_zero():
    env = get_standard_env()
    with pytest.raises(EvaluationError, match="Division by zero"):
        evaluate(parse("(/ 0)"), env)
    with pytest.raises(EvaluationError, match="Division by zero"):
        evaluate(parse("(/ 10 0)"), env)
    with pytest.raises(EvaluationError, match="Division by zero"):
        evaluate(parse("(/ 10 2 0)"), env)

def test_run_function():
    # Test the 'run' function in evaluator.py
    assert run("(+ 1 2)") == LispNumber(3)
    env = get_standard_env()
    assert run("(+ 3 4)", env) == LispNumber(7)

def test_macros_rest_error():
    from plisp.env import Environment
    from plisp.macros import bind_params
    env = Environment()
    # &rest without a symbol following it
    with pytest.raises(EvaluationError, match="&rest must be followed by a symbol"):
        bind_params(("&rest",), [], env)

