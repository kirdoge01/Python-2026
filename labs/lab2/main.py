from colorama import Fore, Style, just_fix_windows_console
from lab_python_oop.circle import Circle
from lab_python_oop.rectangle import Rectangle
from lab_python_oop.square import Square

def main():
    just_fix_windows_console()  # Вызов функции внешнего пакета.
    print("Вариант N = 2")
    n = 2
    figures = (Rectangle(n, n, "синий"), Circle(n, "зелёный"), Square(n))
    import sys
    for tint, figure in zip((Fore.BLUE, Fore.GREEN, Fore.RED), figures):
        print(tint + repr(figure) + Style.RESET_ALL if sys.stdout.isatty() else repr(figure))

if __name__ == "__main__":
    main()
