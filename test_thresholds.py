import unittest
from fractions import Fraction

from run_sybil_pipeline import load_results, threshold


class ThresholdTests(unittest.TestCase):
    def test_exact_tie(self):
        self.assertEqual(threshold(1, 1), 5)
        with self.assertRaises(ValueError):
            threshold(1, 0)

    def test_minimality(self):
        rows = load_results()
        self.assertEqual(len(rows), 15)
        flips = [r for r in rows if r["outcome_changed"] == "True"]
        self.assertEqual([r["k"] for r in flips], [4, 7, 230, 895])
        self.assertEqual(flips[0]["validated"], "False")
        self.assertEqual(flips[1]["runner_up"], "Against")
        for row in rows:
            w, g = Fraction(row["attacker_W"]), Fraction(row["gap_G"])
            self.assertLessEqual((row["k"] - 1) * w**2, (w + g)**2)
            self.assertGreater(row["k"] * w**2, (w + g)**2)
