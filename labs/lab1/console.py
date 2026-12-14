"""Общий ввод и вывод для трёх представлений одного алгоритма."""
import math
import sys

def read_coefficients(args):
    result = []
    for index, name in enumerate("ABC"):
        raw = args[index] if index < len(args) else None
        while True:
            if raw is None:
                raw = input(f"Введите {name}: ")
            try:
                value = float(raw)
                if math.isfinite(value):
                    result.append(value)
                    break
            except ValueError:
                pass
            print(f"{name}: требуется конечное действительное число.")
            raw = None
    return tuple(result)

def run(solver):
    print("A*x^4 + B*x^2 + C = 0")
    try:
        discriminant, roots = solver(*read_coefficients(sys.argv[1:]))
    except EOFError:
        print("Ввод завершён раньше, чем получены три коэффициента.")
        return 2
    if discriminant is not None:
        print(f"D = {discriminant:g}")
    if roots is None:
        print("Решение: любое действительное число.")
    elif roots:
        print("Корни:", ", ".join(f"{r:.10g}" for r in roots))
    else:
        print("Действительных корней нет.")
    return 0
