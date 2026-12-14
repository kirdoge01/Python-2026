"""ЛР5: каталог упражнений с кнопками Telegram."""
import argparse
from telegram_wire import demo, run_polling

EXERCISES = {
    "Моделирование": "Сделай трёхмерную форму из примитивов и сравни силуэт с референсом.",
    "Освещение": "Проверь, как положение одного источника меняет читаемость формы.",
    "Анимация": "Поставь три ключевые позы прыжка: подготовка, полёт, приземление.",
    "О боте": "Бот выдаёт короткие упражнения по 3D-графике.",
}
MENU = (("Моделирование", "Освещение"), ("Анимация", "О боте"))

def handle(_key, text):
    if text in {"/start", "/help"}:
        return "Выбери тему упражнения.", MENU
    return EXERCISES.get(text, "Такой темы нет. Нажми кнопку в меню."), MENU

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--demo", action="store_true")
    args = parser.parse_args()
    if args.demo:
        demo(handle, ("/start", "Моделирование", "Анимация", "неизвестно"))
        return 0
    return run_polling(handle)

if __name__ == "__main__":
    raise SystemExit(main())
