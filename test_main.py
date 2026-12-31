import json
import unittest
from pathlib import Path

from main import analyze


class AnalysisTest(unittest.TestCase):
    def check_result(self, data, expected):
        result = json.loads(json.dumps(analyze(data), allow_nan=False))
        self.assertEqual(result, expected)

    def test_documented_example(self):
        example = Path(__file__).with_name("example.json").read_text(encoding="utf-8")
        self.check_result(json.loads(example), {'unassigned': ['leads'], 'stale': ['notes'], 'counts': {'A': 1, 'B': 0}})

    def test_second_case(self):
        self.check_result({'staff': [], 'assets': {}}, {'unassigned': [], 'stale': [], 'counts': {}})


if __name__ == "__main__":
    unittest.main()
