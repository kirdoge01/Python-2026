import importlib
import io
import math
from pathlib import Path
import subprocess
import sys
import unittest
from contextlib import redirect_stdout

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "lab3-4"))
sys.path.insert(0, str(ROOT / "lab2"))
from lab_python_oop.circle import Circle
from lab_python_oop.rectangle import Rectangle
from lab_python_oop.square import Square
from lab_python_oop.geometric_figure import GeometricFigure
from lab_python_fp.field import field
from lab_python_fp.gen_random import gen_random
from lab_python_fp.unique import Unique
from lab_python_fp.print_result import print_result
from lab_python_fp.cm_timer import cm_timer_1, cm_timer_2
from lab_python_fp import process_data
from lab5.bot import handle
from lab6.bot import Booking, Step
from telegram_wire import dispatch

class Labs(unittest.TestCase):
    def command(self, *args, data=None):
        return subprocess.run((sys.executable, *args), cwd=ROOT, input=data,
                              capture_output=True, text=True, check=True).stdout

    def test_lab1_three_paradigms(self):
        for style in ("procedural", "oop", "functional"):
            for args, result in [
                (("1", "-5", "4"), "Корни: -2, -1, 1, 2"),
                (("1", "-2", "1"), "Корни: -1, 1"),
                (("1", "3", "5"), "Действительных корней нет."),
                (("1", "3", "2"), "Действительных корней нет."),
                (("1", "0", "0"), "Корни: 0"),
                (("0", "1", "-4"), "Корни: -2, 2"),
                (("0", "0", "0"), "любое действительное число"),
            ]:
                with self.subTest(style=style, args=args):
                    self.assertIn(result, self.command(f"lab1/{style}.py", *args))

    def test_lab1_cli_reinput(self):
        text = self.command("lab1/functional.py", "ошибка", "-5", "4", data="NaN\n1\n")
        self.assertEqual(text.count("требуется конечное действительное число"), 2)
        self.assertIn("Корни: -2, -1, 1, 2", text)

    def test_lab2_area_and_repr(self):
        self.assertEqual(Rectangle(2, 2, "синий").area(), 4)
        self.assertAlmostEqual(Circle(2, "зелёный").area(), 4*math.pi)
        self.assertIn("Квадрат", repr(Square(2)))
        self.assertTrue(issubclass(Square, Rectangle))
        with self.assertRaises(TypeError):
            GeometricFigure()
        with self.assertRaises(ValueError):
            Square(0)

    def test_lab2_cli(self):
        output = self.command("lab2/main.py")
        for value in ("N = 2", "синий", "12.5664", "красный"):
            self.assertIn(value, output)

    def test_fp_generators(self):
        self.assertEqual(list(field([{"a": 0}, {"a": None}, {}], "a")), [0])
        self.assertEqual(list(field([{"a": 0, "b": False}, {}], "a", "b")), [{"a": 0, "b": False}])
        self.assertEqual(list(gen_random(4, 2, 2)), [2]*4)
        self.assertTrue(all(1 <= i <= 3 for i in gen_random(50, 1, 3)))
        self.assertEqual(list(Unique(iter(["Б", "б", "А"]), ignore_case=True)), ["Б", "А"])

    def test_fp_decorator_timer_and_pipeline(self):
        result = ["выход"]
        @print_result
        def decorated(value):
            return value
        trace = io.StringIO()
        with redirect_stdout(trace):
            self.assertIs(decorated(result), result)
            for timer in (cm_timer_1, cm_timer_2):
                with self.assertRaisesRegex(ValueError, "пример"):
                    with timer():
                        raise ValueError("пример")
            jobs = process_data.f2(process_data.f1([{"job-name": "Программист C#"},
                       {"job-name": "программист c#"}, {"job-name": "программистка"}]))
            self.assertEqual(jobs, ["Программист C#"])
            final = process_data.f4(process_data.f3(jobs))
        self.assertIn("decorated\nвыход", trace.getvalue())
        self.assertEqual(trace.getvalue().count("time:"), 2)
        salary = int(final[0].split()[-2])
        self.assertTrue(100_000 <= salary <= 200_000)

    def test_lab5_payload_and_unknown(self):
        payloads = []
        def send(**body):
            payloads.append(body)
        for word in ("/start", "Освещение", "у"):
            dispatch({"message": {"chat": {"id": 5}, "text": word}}, handle, send)
        self.assertEqual(payloads[0]["chat_id"], 5)
        self.assertEqual(len(payloads[0]["reply_markup"]["keyboard"]), 2)
        self.assertIn("источника", payloads[1]["text"])
        self.assertIn("нет", payloads[2]["text"])

    def test_lab6_three_states_validation_user_isolation(self):
        bot = Booking()
        a, b = (17, 1), (17, 2)
        bot.handle(a, "/start")
        self.assertEqual(bot.sessions[a]["step"], Step.TOPIC)
        self.assertIn("/start", bot.handle(b, "Анимация")[0])
        bot.handle(a, "Анимация")
        self.assertEqual(bot.sessions[a]["step"], Step.TIME)
        bot.handle(a, "не время")
        self.assertEqual(bot.sessions[a]["step"], Step.TIME)
        bot.handle(a, "10:00")
        self.assertEqual(bot.sessions[a]["step"], Step.CONFIRM)
        self.assertIn("10:00", bot.handle(a, "Подтвердить")[0])
        self.assertNotIn(a, bot.sessions)
        bot.handle(b, "/start")
        self.assertIn("отменена", bot.handle(b, "/cancel")[0])
        self.assertNotIn(b, bot.sessions)

if __name__ == "__main__":
    unittest.main(verbosity=2)
