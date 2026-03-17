from typing import List, Tuple

from plisp.env import Environment
from plisp.types import EvaluationError, LispList, LispValue


def bind_params(params: Tuple[str, ...], args: List[LispValue], env: Environment):
    """Binds arguments to parameters in the given environment, supporting &rest."""
    arg_idx = 0
    param_idx = 0
    while param_idx < len(params):
        p = params[param_idx]
        if p == "&rest":
            if param_idx + 1 >= len(params):
                raise EvaluationError("&rest must be followed by a symbol")
            rest_symbol = params[param_idx + 1]
            rest_args = LispList(tuple(args[arg_idx:]))
            env.define(rest_symbol, rest_args)
            return # &rest consumes all remaining arguments
        else:
            if arg_idx >= len(args):
                # Calculate how many required args were expected
                required_args = []
                for x in params:
                    if x == "&rest":
                        break
                    required_args.append(x)
                raise EvaluationError(
                    f"Expected at least {len(required_args)} arguments, got {len(args)}"
                )
            
            env.define(p, args[arg_idx])
            arg_idx += 1
            param_idx += 1
    
    if arg_idx < len(args):
        raise EvaluationError(f"Expected {len(params)} arguments, got {len(args)}")
