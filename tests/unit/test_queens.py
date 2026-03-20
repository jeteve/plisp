import pytest

from plisp.evaluator import evaluate, get_standard_env
from plisp.parser import parse
from plisp.types import LispNumber


@pytest.fixture
def env():
    return get_standard_env()

def test_eight_queens(env):
    program = """
    (progn
      (defun safe (c board d)
        (if board
            (if (= c (car board))
                0
                (if (= (- c (car board)) d)
                    0
                    (if (= (- (car board) c) d)
                        0
                        (safe c (cdr board) (+ d 1)))))
            1))

      (defun try-cols (n board c size)
        (if (= c 0)
            0
            (+ (if (safe c board 1)
                   (solve (- n 1) (cons c board) size)
                   0)
               (try-cols n board (- c 1) size))))

      (defun solve (n board size)
        (if (= n 0)
            1
            (try-cols n board size size)))

      (solve 4 '() 4))
    """
    res = evaluate(parse(program), env)
    assert res == LispNumber(2)

def test_eight_queens_full(env):
    program = """
    (progn
      (defun safe (c board d)
        (if board
            (if (= c (car board))
                0
                (if (= (- c (car board)) d)
                    0
                    (if (= (- (car board) c) d)
                        0
                        (safe c (cdr board) (+ d 1)))))
            1))

      (defun try-cols (n board c size)
        (if (= c 0)
            0
            (+ (if (safe c board 1)
                   (solve (- n 1) (cons c board) size)
                   0)
               (try-cols n board (- c 1) size))))

      (defun solve (n board size)
        (if (= n 0)
            1
            (try-cols n board size size)))

      (solve 8 '() 8))
    """
    res = evaluate(parse(program), env)
    assert res == LispNumber(92)
