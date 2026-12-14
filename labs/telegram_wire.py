"""Общий адаптер Telegram Bot API; в --demo сеть не используется."""
import json
import os
import re
import sys
import time
from urllib.error import URLError
from urllib.request import Request, urlopen

TOKEN_PATTERN = re.compile(r"[0-9]+:[A-Za-z0-9_-]+")

def api(token, method, **body):
    request = Request(f"https://api.telegram.org/bot{token}/{method}",
                      data=json.dumps(body).encode("utf-8"),
                      headers={"Content-Type": "application/json"})
    with urlopen(request, timeout=35) as response:
        payload = json.load(response)
    if not payload.get("ok"):
        raise ValueError("Telegram API вернул ошибку.")
    return payload["result"]

def dispatch(update, handler, send):
    """Передаёт текст в логику и формирует вызов sendMessage."""
    message = update.get("message", {})
    if not isinstance(message.get("text"), str) or not message.get("chat"):
        return
    chat_id = message["chat"]["id"]
    key = (chat_id, message.get("from", {}).get("id", chat_id))
    answer, rows = handler(key, message["text"].strip())
    if answer is not None:
        markup = {"keyboard": [[{"text": choice} for choice in row] for row in rows],
                  "resize_keyboard": True} if rows else {"remove_keyboard": True}
        send(chat_id=chat_id, text=answer, reply_markup=markup)

def run_polling(handler):
    token = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
    if not TOKEN_PATTERN.fullmatch(token):
        print("Задайте собственный TELEGRAM_BOT_TOKEN в переменной среды.", file=sys.stderr)
        return 2
    print("Ожидание сообщений Telegram. Выход: Ctrl+C.")
    offset = 0
    try:
        while True:
            try:
                for update in api(token, "getUpdates", offset=offset, timeout=25,
                                  allowed_updates=["message"]):
                    dispatch(update, handler, lambda **body: api(token, "sendMessage", **body))
                    offset = update["update_id"] + 1
            except (URLError, ValueError, TimeoutError):
                print("Нет ответа API. Проверьте сеть и токен. Повтор через 5 секунд.",
                      file=sys.stderr)
                time.sleep(5)
    except KeyboardInterrupt:
        return 0

def demo(handler, messages):
    def show(*, chat_id, text, reply_markup):
        print(f"Бот: {text}")
        if "keyboard" in reply_markup:
            rows = [" / ".join(button["text"] for button in row)
                    for row in reply_markup["keyboard"]]
            print("Кнопки:", " | ".join(rows))
        else:
            print("Клавиатура скрыта.")

    print("Локальная демонстрация Telegram Bot API (без сети).")
    for number, line in enumerate(messages, 1):
        print(f"Пользователь: {line}")
        dispatch({"update_id": number,
                  "message": {"chat": {"id": 100}, "from": {"id": 10}, "text": line}},
                 handler, show)
