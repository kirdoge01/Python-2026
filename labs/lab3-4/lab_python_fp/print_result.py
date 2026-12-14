from functools import wraps

def print_result(func):
    @wraps(func)
    def wrapped(*args, **kwargs):
        value = func(*args, **kwargs)
        print(func.__name__)
        if isinstance(value, dict):
            for key, entry in value.items():
                print(f"{key} = {entry}")
        elif isinstance(value, list):
            for entry in value:
                print(entry)
        else:
            print(value)
        return value
    return wrapped

@print_result
def demo(value):
    return value

if __name__ == "__main__":
    for value in (8, "готово", {"Монитор": 2, "Кабель": 1}, [2, 1]):
        demo(value)
