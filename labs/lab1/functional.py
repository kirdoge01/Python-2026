"""Функциональный подход: чистые функции, match и композиция."""
from math import sqrt
from itertools import chain
from console import run

def reduced(a, b, c):
    match (a, b, c):
        case (0, 0, 0):
            return None, None
        case (0, 0, _):
            return None, ()
        case (0, _, _):
            return None, (-c / b,)
        case _:
            d = b*b - 4*a*c
            match d:
                case x if x < 0:
                    return d, ()
                case 0:
                    return d, (-b/(2*a),)
                case _:
                    return d, tuple(map(lambda s: (-b+s*sqrt(d))/(2*a), (-1, 1)))

def expand(y):
    match y:
        case 0:
            return (0.0,)
        case x if x > 0:
            return (-sqrt(x), sqrt(x))
        case _:
            return ()

def solve(a, b, c):
    d, values = reduced(a, b, c)
    return d, None if values is None else tuple(sorted(set(chain.from_iterable(map(expand, values)))))

if __name__ == "__main__":
    raise SystemExit(run(solve))
