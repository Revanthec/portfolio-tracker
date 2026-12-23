import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from portfolio_tracker import Holding, load_holdings, summarize


class TestPortfolioTracker(unittest.TestCase):
    def test_value(self):
        self.assertEqual(Holding("ONDS", 2000, 5.15).value, 10300.0)

    def test_load_and_summarize(self):
        with tempfile.NamedTemporaryFile(
            "w", suffix=".csv", delete=False
        ) as f:
            f.write("ticker,shares,price\nONDS,2000,5.15\nSOFI,1509,13.06\n")
            path = f.name
        try:
            holdings = load_holdings(path)
            self.assertEqual(len(holdings), 2)
            out = summarize(holdings)
            self.assertIn("TOTAL", out)
            self.assertIn("30,007.54", out)
        finally:
            os.unlink(path)

    def test_bad_columns(self):
        with tempfile.NamedTemporaryFile(
            "w", suffix=".csv", delete=False
        ) as f:
            f.write("a,b,c\n1,2,3\n")
            path = f.name
        try:
            with self.assertRaises(ValueError):
                load_holdings(path)
        finally:
            os.unlink(path)


if __name__ == "__main__":
    unittest.main()
