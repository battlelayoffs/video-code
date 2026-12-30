"""The practice levels: our answers pass, the empty files don't, common mistakes are caught."""

import inspect
import io
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

import discount_engine
import exercise_solution
import step4_simple
import step5_changes

PRACTICE = Path(__file__).resolve().parent / "practice"
sys.path.insert(0, str(PRACTICE))

import cart  # noqa: E402
import check  # noqa: E402
import offers  # noqa: E402


def run(level, answer=False):
    out = io.StringIO()
    with redirect_stdout(out):
        code = check.main(level, answer)
    return code, out.getvalue()


class Practice(unittest.TestCase):
    def test_our_answers_pass(self):
        for level in check.LEVELS:
            with self.subTest(level=level):
                self.assertEqual(run(level, answer=True)[0], 0)

    def test_the_files_start_unsolved(self):
        for level in check.LEVELS:
            with self.subTest(level=level):
                self.assertEqual(run(level)[0], 1)

    def test_common_mistakes_are_caught(self):
        one = (PRACTICE / "answers/level1.py").read_text(encoding="utf-8")
        two = (PRACTICE / "answers/level2.py").read_text(encoding="utf-8")
        three = (PRACTICE / "answers/level3.py").read_text(encoding="utf-8")
        for level, text, said in (
            ("2", two.replace('percent = min(price * 10 / 100, Decimal("120"))',
                              "percent = price * 10 / 100"), "both paths"),
            ("1", one.replace("to_paise(price)", "round(price, 2)"), "send half up"),
            ("3", three.replace("return min(", "return max("), "smaller one"),
            ("1", "def total(cart):\n    return cart.nothing\n", "line 2"),
            ("1", "def total(cart:\n    return 1\n", "SyntaxError"),
        ):
            with self.subTest(said=said), tempfile.TemporaryDirectory() as folder:
                Path(folder, f"level{level}.py").write_text(text, encoding="utf-8")
                home, check.HERE = check.HERE, Path(folder).resolve()
                try:
                    code, out = run(level)
                finally:
                    check.HERE = home
                self.assertEqual(code, 1)
                self.assertIn(said, out)

    def test_same_code_as_in_the_video(self):
        def text(module, name):
            return inspect.getsource(getattr(module, name))

        for mine, video, names in (
            (cart, step4_simple, ("to_paise", "CartItem", "Cart")),
            (offers, discount_engine, ("Offer", "PercentOff", "FlatOff", "BuyGetFree", "InOrder", "BestOf")),
        ):
            for name in names:
                self.assertEqual(text(mine, name), text(video, name))
        for n, video, name in (("1", step4_simple, "total"), ("2", step5_changes, "total"),
                               ("3", discount_engine, "UpTo"), ("4", exercise_solution, "NeverMoreThan")):
            source = (PRACTICE / f"answers/level{n}.py").read_text(encoding="utf-8")
            block = inspect.getsource(getattr(video, name)).strip()
            self.assertIn(block, source)


if __name__ == "__main__":
    unittest.main()
