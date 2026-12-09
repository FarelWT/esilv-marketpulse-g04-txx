import csv
import json
import unittest
from pathlib import Path
from datetime import date

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "sample"


class TestSampleData(unittest.TestCase):

    def test_instruments_json(self):
        with open(DATA / "instruments.json") as f:
            data = json.load(f)

        self.assertTrue(data)

    def test_prices_csv(self):
        with open(DATA / "prices.csv") as f:
            rows = list(csv.DictReader(f))

        self.assertTrue(rows)

        for row in rows:
            self.assertGreater(float(row["close"]), 0)
            date.fromisoformat(row["date"])

    def test_sample_files_exist(self):
        self.assertTrue((DATA / "prices.csv").is_file())
        self.assertTrue((DATA / "instruments.json").is_file())


if __name__ == "__main__":
    unittest.main(verbosity=2)
