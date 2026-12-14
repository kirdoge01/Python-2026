"""Процедурный подход: функции, ветвления и циклы."""
from math import sqrt
from console import run

def solve(a, b, c):
    if a == 0:
        if b == 0:
            return None, None if c == 0 else ()
        d, values = None, [-c / b]
    else:
        d = b*b - 4*a*c
        if d < 0:
            return d, ()
        if d == 0:
            values = [-b / (2*a)]
        else:
            values = [(-b - sqrt(d))/(2*a), (-b + sqrt(d))/(2*a)]
    roots = set()
    for y in values:
        if y > 0:
            roots.update((-sqrt(y), sqrt(y)))
        elif y == 0:
            roots.add(0.0)
    return d, tuple(sorted(roots))

if __name__ == "__main__":
    raise SystemExit(run(solve))
