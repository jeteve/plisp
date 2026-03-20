from plisp.env import Environment
from plisp.macros import bind_params
from plisp.types import (
    Continuation,
    EvaluationError,
    LispCallable,
    LispFunction,
    LispList,
    LispMacro,
    LispNumber,
    LispSymbol,
    LispValue,
)


def evaluate(val: LispValue, env: Environment) -> LispValue:
    """Evaluate an expression in an environment using a trampoline for TCO."""
    curr_val = val
    curr_env = env
    while True:
        try:
            res = _evaluate_step(curr_val, curr_env)
        except EvaluationError:
            raise
        except Exception as e:
            raise EvaluationError(
                f"Unexpected error during evaluation: {str(e)}"
            ) from e

        if isinstance(res, Continuation):
            curr_val = res.val
            curr_env = res.env
        else:
            return res


def _evaluate_step(val: LispValue, env: Environment) -> LispValue:
    """Evaluate one step of an expression."""
    match val:
        case LispNumber():
            return val
        case LispSymbol(name=name):
            try:
                return env.lookup(name)
            except Exception as e:
                raise EvaluationError(f"Symbol lookup failed: {name}") from e
        case LispList(elements=elements):
            if not elements:
                return val

            # Special forms (don't evaluate arguments first)
            match elements[0]:
                case LispSymbol(name="defun"):
                    # (defun name (params) body)
                    if len(elements) < 4:
                        raise EvaluationError(
                            "defun requires at least 4 elements: "
                            "(defun name (params) body)"
                        )
                    if not isinstance(elements[1], LispSymbol):
                        raise EvaluationError(
                            f"defun name must be a symbol, got "
                            f"{type(elements[1]).__name__}"
                        )
                    if not isinstance(elements[2], LispList):
                        raise EvaluationError(
                            f"defun params must be a list, got "
                            f"{type(elements[2]).__name__}"
                        )

                    name = elements[1].name
                    params = []
                    for p in elements[2].elements:
                        if not isinstance(p, LispSymbol):
                            raise EvaluationError(
                                f"defun parameter must be a symbol, got "
                                f"{type(p).__name__}"
                            )
                        params.append(p.name)

                    body = elements[3]
                    func = LispFunction(tuple(params), body, env)
                    env.define(name, func)
                    return func
                case LispSymbol(name="defmacro"):
                    # (defmacro name (params) body)
                    if len(elements) < 4:
                        raise EvaluationError(
                            "defmacro requires at least 4 elements: "
                            "(defmacro name (params) body)"
                        )
                    if not isinstance(elements[1], LispSymbol):
                        raise EvaluationError(
                            f"defmacro name must be a symbol, got "
                            f"{type(elements[1]).__name__}"
                        )
                    if not isinstance(elements[2], LispList):
                        raise EvaluationError(
                            f"defmacro params must be a list, got "
                            f"{type(elements[2]).__name__}"
                        )

                    name = elements[1].name
                    params = []
                    for p in elements[2].elements:
                        if not isinstance(p, LispSymbol):
                            raise EvaluationError(
                                f"defmacro parameter must be a symbol, got "
                                f"{type(p).__name__}"
                            )
                        params.append(p.name)

                    body = elements[3]
                    macro = LispMacro(tuple(params), body, env)
                    env.define(name, macro)
                    return macro
                case LispSymbol(name="setq"):
                    # (setq var val)
                    if len(elements) != 3:
                        raise EvaluationError(
                            "setq requires exactly 3 elements: (setq var val)"
                        )
                    if not isinstance(elements[1], LispSymbol):
                        raise EvaluationError(
                            f"setq variable must be a symbol, got "
                            f"{type(elements[1]).__name__}"
                        )
                    name = elements[1].name
                    value = evaluate(elements[2], env)
                    env.set_value(name, value)
                    return value
                case LispSymbol(name="progn"):
                    # (progn e1 e2 ... en)
                    if len(elements) == 1:
                        return LispList(tuple())
                    for expr in elements[1:-1]:
                        evaluate(expr, env)
                    return Continuation(elements[-1], env)
                case LispSymbol(name="if"):
                    # (if cond then else)
                    if len(elements) < 3:
                        raise EvaluationError(
                            "if requires at least condition and then-branch"
                        )
                    cond_val = evaluate(elements[1], env)
                    if is_truthy(cond_val):
                        return Continuation(elements[2], env)
                    else:
                        if len(elements) > 3:
                            return Continuation(elements[3], env)
                        else:
                            return LispList(tuple())  # Nil if no else branch
                case LispSymbol(name="quote"):
                    # (quote arg)
                    if len(elements) != 2:
                        raise EvaluationError("quote requires exactly one argument")
                    return elements[1]

            # Application: evaluate first element to get callable or macro
            fn = evaluate(elements[0], env)

            if isinstance(fn, LispMacro):
                # Macro expansion
                macro_args = list(elements[1:])
                new_env = Environment(fn.env)
                bind_params(fn.params, macro_args, new_env)
                # Macro body is evaluated in its lexical environment
                expanded = evaluate(fn.body, new_env)
                # Result of expansion is evaluated in the CALLER'S environment
                return Continuation(expanded, env)

            # Evaluate arguments for functions and callables
            args = [evaluate(arg, env) for arg in elements[1:]]

            match fn:
                case LispCallable(fn=builtin_fn):
                    try:
                        return builtin_fn(*args)
                    except EvaluationError:
                        raise
                    except Exception as e:
                        raise EvaluationError(
                            f"Error calling builtin function: {str(e)}"
                        ) from e
                case LispFunction(params=params, body=body, env=fn_env):
                    # Create new environment
                    new_env = Environment(fn_env)
                    bind_params(params, args, new_env)
                    # Return continuation for body
                    return Continuation(body, new_env)
                case _:
                    raise EvaluationError(
                        f"First element of list must be callable or macro, got "
                        f"{type(fn).__name__}"
                    )
        case _:
            raise EvaluationError(f"Unknown expression type: {type(val).__name__}")



def is_truthy(val: LispValue) -> bool:
    """Determines if a LispValue is truthy."""
    if isinstance(val, LispNumber):
        return val.value != 0
    if isinstance(val, LispList) and not val.elements:
        return False
    return True


def get_standard_env() -> Environment:
    """Create a standard environment with builtins."""
    env = Environment()

    def add(*args: LispValue) -> LispNumber:
        res = 0
        for arg in args:
            if not isinstance(arg, LispNumber):
                raise EvaluationError(f"+ requires numbers, got {type(arg).__name__}")
            res += arg.value
        return LispNumber(res)

    def sub(*args: LispValue) -> LispNumber:
        if not args:
            raise EvaluationError("- requires at least 1 argument")
        if len(args) == 1:
            if not isinstance(args[0], LispNumber):
                raise EvaluationError(
                    f"- requires numbers, got {type(args[0]).__name__}"
                )
            return LispNumber(-args[0].value)

        if not isinstance(args[0], LispNumber):
            raise EvaluationError(f"- requires numbers, got {type(args[0]).__name__}")
        res = args[0].value
        for arg in args[1:]:
            if not isinstance(arg, LispNumber):
                raise EvaluationError(f"- requires numbers, got {type(arg).__name__}")
            res -= arg.value
        return LispNumber(res)

    def mul(*args: LispValue) -> LispNumber:
        res = 1
        for arg in args:
            if not isinstance(arg, LispNumber):
                raise EvaluationError(f"* requires numbers, got {type(arg).__name__}")
            res *= arg.value
        return LispNumber(res)

    def div(*args: LispValue) -> LispNumber:
        if not args:
            raise EvaluationError("/ requires at least 1 argument")

        if not isinstance(args[0], LispNumber):
            raise EvaluationError(f"/ requires numbers, got {type(args[0]).__name__}")
        res = args[0].value

        if len(args) == 1:
            if res == 0:
                raise EvaluationError("Division by zero")
            return LispNumber(1 // res)

        for arg in args[1:]:
            if not isinstance(arg, LispNumber):
                raise EvaluationError(f"/ requires numbers, got {type(arg).__name__}")
            if arg.value == 0:
                raise EvaluationError("Division by zero")
            res //= arg.value
        return LispNumber(res)

    def eq(*args: LispValue) -> LispNumber:
        if len(args) != 2:
            raise EvaluationError(f"= requires 2 arguments, got {len(args)}")
        return LispNumber(1 if args[0] == args[1] else 0)

    def lt(*args: LispValue) -> LispNumber:
        if len(args) != 2:
            raise EvaluationError(f"< requires 2 arguments, got {len(args)}")
        if not isinstance(args[0], LispNumber) or not isinstance(args[1], LispNumber):
            raise EvaluationError("< requires numbers")
        return LispNumber(1 if args[0].value < args[1].value else 0)

    def gt(*args: LispValue) -> LispNumber:
        if len(args) != 2:
            raise EvaluationError(f"> requires 2 arguments, got {len(args)}")
        if not isinstance(args[0], LispNumber) or not isinstance(args[1], LispNumber):
            raise EvaluationError("> requires numbers")
        return LispNumber(1 if args[0].value > args[1].value else 0)

    def car(*args: LispValue) -> LispValue:
        if len(args) != 1:
            raise EvaluationError(f"car requires exactly 1 argument, got {len(args)}")
        lst = args[0]
        if not isinstance(lst, LispList):
            raise EvaluationError(f"car requires a list, got {type(lst).__name__}")
        if not lst.elements:
            raise EvaluationError("car of empty list")
        return lst.elements[0]

    def cdr(*args: LispValue) -> LispList:
        if len(args) != 1:
            raise EvaluationError(f"cdr requires exactly 1 argument, got {len(args)}")
        lst = args[0]
        if not isinstance(lst, LispList):
            raise EvaluationError(f"cdr requires a list, got {type(lst).__name__}")
        if not lst.elements:
            raise EvaluationError("cdr of empty list")
        return LispList(lst.elements[1:])

    def cons(*args: LispValue) -> LispList:
        if len(args) != 2:
            raise EvaluationError(
                f"cons requires exactly 2 arguments, got {len(args)}"
            )
        elem, lst = args
        if not isinstance(lst, LispList):
            raise EvaluationError(
                f"cons second argument must be a list, got {type(lst).__name__}"
            )
        return LispList((elem,) + lst.elements)

    def lisp_list(*args: LispValue) -> LispList:
        return LispList(args)

    env.define("+", LispCallable(add))
    env.define("-", LispCallable(sub))
    env.define("*", LispCallable(mul))
    env.define("/", LispCallable(div))
    env.define("=", LispCallable(eq))
    env.define("<", LispCallable(lt))
    env.define(">", LispCallable(gt))
    env.define("car", LispCallable(car))
    env.define("cdr", LispCallable(cdr))
    env.define("cons", LispCallable(cons))
    env.define("list", LispCallable(lisp_list))

    return env


def run(source: str, env: Environment | None = None) -> LispValue:
    """Parse and evaluate a Lisp expression."""
    from plisp.parser import parse

    if env is None:
        env = get_standard_env()
    return evaluate(parse(source), env)
