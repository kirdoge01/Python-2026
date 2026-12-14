import argparse
import json
import random
from pathlib import Path
if __package__:
    from .cm_timer import cm_timer_1
    from .field import field
    from .gen_random import gen_random
    from .print_result import print_result
    from .unique import Unique
else:
    from cm_timer import cm_timer_1
    from field import field
    from gen_random import gen_random
    from print_result import print_result
    from unique import Unique

@print_result
def f1(rows):
    return sorted(Unique(field(rows, "job-name"), ignore_case=True), key=str.casefold)

@print_result
def f2(names):
    return list(filter(lambda name: name.casefold().split()[:1] == ["программист"], names))

@print_result
def f3(names):
    return list(map(lambda name: name + " с опытом Python", names))

@print_result
def f4(names):
    salaries = gen_random(len(names), 100_000, 200_000)
    return [f"{name}, зарплата {salary} руб." for name, salary in zip(names, salaries)]

def main():
    parser = argparse.ArgumentParser(description="Функциональная обработка вакансий.")
    parser.add_argument("path", type=Path)
    parser.add_argument("--seed", type=int)
    args = parser.parse_args()
    random.seed(args.seed)
    with args.path.open(encoding="utf-8-sig") as file:
        data = json.load(file)
    with cm_timer_1():
        f4(f3(f2(f1(data))))

if __name__ == "__main__":
    main()
