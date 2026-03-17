from plisp import run
from plisp.types import LispNumber


def test_quickstart_arithmetic():
    res = run("(+ 1 2)")
    assert res == LispNumber(3)
    print("Arithmetic test passed")

def test_quickstart_nested():
    res = run("(* 2 (+ 3 4))")
    assert res == LispNumber(14)
    print("Nested test passed")

def test_quickstart_defun():
    from plisp import get_standard_env
    env = get_standard_env()
    run("(defun square (x) (* x x))", env)
    res = run("(square 4)", env)
    assert res == LispNumber(16)
    print("Defun test passed")

if __name__ == "__main__":
    test_quickstart_arithmetic()
    test_quickstart_nested()
    test_quickstart_defun()
    print("All quickstart tests passed!")
