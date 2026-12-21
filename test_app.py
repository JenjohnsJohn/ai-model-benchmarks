import unittest
import app


class Tests(unittest.TestCase):
    def test_baseline(self):
        rows = [("yes","yes",2), ("no","maybe",3)]
        self.assertEqual(app.report(rows), {"accuracy":0.5,"failures":[1],"cost_micros":5,"count":2})
        for invalid in [[], [("a","a",-1)]]:
            with self.assertRaises(ValueError):
                app.report(invalid)
