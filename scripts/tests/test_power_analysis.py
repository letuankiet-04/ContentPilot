"""Synthetic planning checks, independent of the research dataset."""
import unittest
from unittest.mock import patch

import numpy as np

from scripts import power_analysis as power
from scripts.compute_metric import holm


@patch.object(power, "REPS", 250)
class PowerAnalysis(unittest.TestCase):
    def test_repeatable(self):
        result = power.simulate(200, .20)
        self.assertEqual(result, power.simulate(200, .20))
        self.assertTrue(0 < result["zero_rate"] < 1)
        p = result["rejection"]
        self.assertAlmostEqual(result["mc_se"], np.sqrt(p * (1-p) / 250))

    def test_holm_matches_evaluation(self):
        cases = [(.024, .8), (.025, .8), (.04, .02), (.05, .01), (.04, .03)]
        expected = np.mean([holm(dict(a=a, b=b))["a"] < .05 for a, b in cases])
        with patch.object(power, "wilcoxon") as test:
            test.return_value.pvalue = np.array(cases * 50)
            self.assertAlmostEqual(power.simulate(200, .20)["rejection"], expected)

    def test_small_samples_rejected(self):
        with self.assertRaisesRegex(ValueError, "exact"):
            power.simulate(16, .20)
