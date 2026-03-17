import pytest

from plisp.env import Environment
from plisp.types import EvaluationError, LispNumber


def test_environment_define_lookup():
    env = Environment()
    val = LispNumber(42)
    env.define("foo", val)
    assert env.lookup("foo") == val

def test_environment_lookup_not_found():
    env = Environment()
    with pytest.raises(EvaluationError):
        env.lookup("not-found")

def test_environment_nested_lookup():
    parent = Environment()
    parent.define("x", LispNumber(10))
    parent.define("y", LispNumber(20))
    
    child = Environment(parent=parent)
    child.define("y", LispNumber(30))
    
    assert child.lookup("x") == LispNumber(10)
    assert child.lookup("y") == LispNumber(30)
    assert parent.lookup("y") == LispNumber(20)

def test_environment_redefine():
    env = Environment()
    env.define("x", LispNumber(1))
    env.define("x", LispNumber(2))
    assert env.lookup("x") == LispNumber(2)
