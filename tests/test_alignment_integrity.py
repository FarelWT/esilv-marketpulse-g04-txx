import sys
import unittest

sys.path.insert(0, "src")

from analytics import align_series

class TestAlignmentIntegrity(unittest.TestCase):

    def test_input_preservation(self):
        a = [
            {"date": "2026-09-02", "close": 102},
            {"date": "2026-09-01", "close": 100}
        ]

        b = [
            {"date": "2026-09-01", "close": 200}
        ]

        original = [row.copy() for row in a]

        x, y = align_series(a, b)

        self.assertEqual(a, original)
        self.assertEqual(x[0]["date"], y[0]["date"])

    def test_empty_input(self):
        self.assertEqual(
            align_series([], []), ([], [])
        )

if __name__ == "__main__":
    unittest.main(verbosity=2)
