import json
from pathlib import Path
import unittest

import intensity as model


class TestAnalysis(unittest.TestCase):
    def setUp(self):
        self.sample = json.loads(Path(__file__).with_name('example.json').read_text(encoding="utf-8"))

    def test_example(self):
        self.assertEqual(model.analyze(self.sample), json.loads(Path(__file__).with_name("result.json").read_text()))

    def test_incomplete_row(self):
        self.sample["cover"][0].pop()
        with self.assertRaises(ValueError):
            model.analyze(self.sample)

    def test_fraction(self):
        r = model.analyze(self.sample)
        self.assertEqual(r["west"]["developed_pct"], 66.67)
        self.assertEqual(r["west"]["impervious_pct"], 41.67)
        self.sample["weights"]["low"] = -1
        with self.assertRaises(ValueError):
            model.analyze(self.sample)


if __name__ == "__main__":
    unittest.main()
