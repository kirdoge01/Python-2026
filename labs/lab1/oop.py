"""Объект хранит коэффициенты и решает собственное уравнение."""
from dataclasses import dataclass
from math import sqrt
from console import run

@dataclass(frozen=True)
class Equation:
    a: float
    b: float
    c: float

    def reduced(self):
        a, b, c = self.a, self.b, self.c
        if a == 0:
            if b != 0:
                return None, (-c / b,)
            return None, None if c == 0 else ()
        d = b**2 - 4*a*c
        return d, tuple((-b + sign*sqrt(d))/(2*a) for sign in (-1, 1)) if d >= 0 else ()

    def solve(self):
        d, values = self.reduced()
        if values is None:
            return d, None
        result = {0.0 if y == 0 else sign*sqrt(y)
                  for y in values if y >= 0 for sign in (-1, 1)}
        return d, tuple(sorted(result))

if __name__ == "__main__":
    raise SystemExit(run(lambda a, b, c: Equation(a, b, c).solve()))
