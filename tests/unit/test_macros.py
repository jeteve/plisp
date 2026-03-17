import pytest

from plisp.evaluator import evaluate, get_standard_env
from plisp.parser import parse
from plisp.types import EvaluationError, LispList, LispMacro, LispNumber, LispSymbol


@pytest.fixture
def env():
    return get_standard_env()

def test_defmacro_basic(env):
    # (defmacro set-to-one (var) (list 'setq var 1))
    # Since we don't have backquote yet, we use list/quote
    res = evaluate(parse("(defmacro set-to-one (var) (list 'setq var 1))"), env)
    assert isinstance(res, LispMacro)
    
    evaluate(parse("(setq x 10)"), env)
    assert env.lookup("x") == LispNumber(10)
    
    evaluate(parse("(set-to-one x)"), env)
    assert env.lookup("x") == LispNumber(1)

def test_macro_unless(env):
    # (defmacro unless (condition &rest body)
    #   (list 'if (list 'not condition) (cons 'progn body)))
    program = (
        "(defmacro unless (condition &rest body) "
        "(list 'if (list 'not condition) (cons 'progn body)))"
    )
    evaluate(parse(program), env)
    
    # We need to make sure 'not' and 'progn' are available or we define them
    evaluate(parse("(defun not (x) (if x 0 1))"), env)
    # progn as a special form or builtin. Let's assume it's implemented.
    
    assert evaluate(parse("(unless (= 1 2) 42)"), env) == LispNumber(42)
    assert evaluate(parse("(unless (= 1 1) 42)"), env) == LispList(tuple())

def test_macro_expansion_is_not_hygienic(env):
    # Macros are NOT hygienic per the spec.
    # (defmacro sneak-set (v) (list 'setq 'hidden v))
    evaluate(parse("(defmacro sneak-set (v) (list 'setq 'hidden v))"), env)
    
    # (defun test-macro () (let ((hidden 0)) (sneak-set 10) hidden))
    # We don't have 'let' yet, but we can use defun to create a scope if we had it.
    # For now, just test top-level non-hygiene.
    # (which is just normal behavior for this kind of macro)
    
    evaluate(parse("(sneak-set 100)"), env)
    assert env.lookup("hidden") == LispNumber(100)

def test_macro_arguments_not_evaluated(env):
    # (defmacro macro-no-eval (arg) (list 'quote arg))
    evaluate(parse("(defmacro macro-no-eval (arg) (list 'quote arg))"), env)
    
    # (macro-no-eval (+ 1 2)) should return (+ 1 2) as a list, not 3.
    res = evaluate(parse("(macro-no-eval (+ 1 2))"), env)
    assert isinstance(res, LispList)
    assert res.elements[0] == LispSymbol("+")

def test_defmacro_error_cases(env):
    with pytest.raises(EvaluationError, match="defmacro requires at least 4 elements"):
        evaluate(parse("(defmacro my-macro (x))"), env)
    with pytest.raises(EvaluationError, match="defmacro name must be a symbol"):
        evaluate(parse("(defmacro 123 (x) x)"), env)
    with pytest.raises(EvaluationError, match="defmacro params must be a list"):
        evaluate(parse("(defmacro my-macro x x)"), env)

def test_setq_in_nested_env(env):
    evaluate(parse("(setq x 10)"), env)
    # (defun test-setq () (setq x 20))
    evaluate(parse("(defun test-setq () (setq x 20))"), env)
    evaluate(parse("(test-setq)"), env)
    assert env.lookup("x") == LispNumber(20)

def test_setq_new_variable(env):
    evaluate(parse("(setq y 30)"), env)
    assert env.lookup("y") == LispNumber(30)

def test_setq_error_cases(env):
    with pytest.raises(EvaluationError, match="setq requires exactly 3 elements"):
        evaluate(parse("(setq x)"), env)
    with pytest.raises(EvaluationError, match="setq variable must be a symbol"):
        evaluate(parse("(setq 123 456)"), env)

def test_progn_basic(env):
    assert evaluate(parse("(progn 1 2 3)"), env) == LispNumber(3)
    assert evaluate(parse("(progn)"), env) == LispList(tuple())

def test_bind_params_error_cases(env):
    # &rest must be followed by a symbol
    with pytest.raises(EvaluationError, match="&rest must be followed by a symbol"):
        # This will fail during defun or defmacro IF we check it there.
        # Currently, evaluator.py doesn't check it when creating LispFunction/Macro, 
        # it will only fail when called.
        evaluate(parse("(defun bad-rest (x &rest) x)"), env)
        evaluate(parse("(bad-rest 1)"), env)
    
    # Expected at least 2 arguments, got 1
    evaluate(parse("(defun two-args (x y) (+ x y))"), env)
    with pytest.raises(EvaluationError, match="Expected at least 2 arguments, got 1"):
        evaluate(parse("(two-args 1)"), env)

    # Expected 2 arguments, got 3
    with pytest.raises(EvaluationError, match="Expected 2 arguments, got 3"):
        evaluate(parse("(two-args 1 2 3)"), env)

def test_bind_params_rest_insufficient_args(env):
    # (defun f (x &rest y) x)
    # Expected at least 1 argument, but called with 0
    evaluate(parse("(defun rest-fn (x &rest y) x)"), env)
    with pytest.raises(EvaluationError, match="Expected at least 1 arguments, got 0"):
        evaluate(parse("(rest-fn)"), env)

