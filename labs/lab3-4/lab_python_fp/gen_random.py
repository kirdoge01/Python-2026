from random import randint, seed

def gen_random(num_count, begin, end):
    """Генератор целых чисел с включёнными границами."""
    for _ in range(num_count):
        yield randint(begin, end)

if __name__ == "__main__":
    seed(23)
    print("Шесть значений из [1, 4]:", list(gen_random(6, 1, 4)))
