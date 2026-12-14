"""ЛР6: запись на занятие по 3D-графике, конечный автомат."""
import argparse
from enum import Enum, auto
from telegram_wire import demo, run_polling

class Step(Enum):
    TOPIC = auto()
    TIME = auto()
    CONFIRM = auto()

TOPICS = ("Моделирование", "Анимация")
TIMES = ("10:00", "15:00")
CANCEL = ("Отмена",)

class Booking:
    def __init__(self):
        self.sessions = {}

    def handle(self, key, text):
        if text == "/start":
            self.sessions[key] = {"step": Step.TOPIC}
            return "Какое занятие выбрать?", (TOPICS, CANCEL)
        if text in {"/cancel", "Отмена"}:
            self.sessions.pop(key, None)
            return "Заявка отменена.", ()
        session = self.sessions.get(key)
        if session is None:
            return "Для новой заявки отправь /start.", ()
        match session["step"]:
            case Step.TOPIC:
                if text not in TOPICS:
                    return "Выбери занятие кнопкой.", (TOPICS, CANCEL)
                session.update(topic=text, step=Step.TIME)
                return "Выбери время занятия.", (TIMES, CANCEL)
            case Step.TIME:
                if text not in TIMES:
                    return "Выбери один из доступных сеансов.", (TIMES, CANCEL)
                session.update(time=text, step=Step.CONFIRM)
                return f"Заявка: {session['topic']}, {text}. Подтвердить?", (("Подтвердить", "Отмена"),)
            case Step.CONFIRM:
                if text != "Подтвердить":
                    return "Подтверди или отмени заявку.", (("Подтвердить", "Отмена"),)
                self.sessions.pop(key)
                return f"Заявка завершена: {session['topic']}, {session['time']}.", ()

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--demo", action="store_true")
    args = parser.parse_args()
    handle = Booking().handle
    if args.demo:
        demo(handle, ("/start", "Анимация", "неизвестно", "15:00", "Подтвердить",
                      "/start", "Отмена", "Подтвердить"))
        return 0
    return run_polling(handle)

if __name__ == "__main__":
    raise SystemExit(main())
