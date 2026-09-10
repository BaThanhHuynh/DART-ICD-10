"""Small-tree exhaustive oracles for target-specific CP adaptations."""
import itertools
import math
import unittest

import numpy as np

from dart_icd_v2.core import ICDHierarchy, calibrate_dual_risk
from dart_icd_v2.families import build_family_sequence
from dart_icd_v2.target_baselines import calibrate_target, monte_carlo_index


def tree():
    return ICDHierarchy(root="R", children={"R": ("a", "b", "c")},
                        leaf_labels={"a", "b", "c"})


class LacFamilyTests(unittest.TestCase):
    def test_exhaustive_probability_simplex_and_thresholds(self):
        hierarchy = tree()
        # All distributions with masses in multiples of 1/4, including ties/zeros.
        for weights in itertools.product(range(5), repeat=3):
            if sum(weights) != 4:
                continue
            p = dict(zip("abc", (w / 4 for w in weights)))
            seq = build_family_sequence(hierarchy, p, "lac", grid_size=5)
            self.assertEqual(seq[0], frozenset())
            self.assertEqual(seq[-1], hierarchy.leaf_labels)
            # Enumerate every subset and identify the one satisfying membership iff.
            for i in range(1, 5):
                candidates = [frozenset(s) for size in range(4)
                              for s in itertools.combinations("abc", size)
                              if all((label in s) == (1 - p[label] <= i / 4)
                                     for label in "abc")]
                self.assertEqual([seq[i]], candidates)
                self.assertLessEqual(seq[i - 1], seq[i])

    def test_different_cases_share_absolute_thresholds(self):
        seq = build_family_sequence(tree(), {"a": .5, "b": .3, "c": .2}, "lac", grid_size=11)
        self.assertEqual(seq[5], frozenset({"a"}))
        self.assertEqual(seq[7], frozenset({"a", "b"}))
        with self.assertRaises(ValueError):
            build_family_sequence(tree(), {"a": 1}, "lac", grid_size=2)


class TargetCalibrationTests(unittest.TestCase):
    def setUp(self):
        self.seq = (frozenset(), frozenset("a"), frozenset("ab"), frozenset("abc"))

    def test_all_nonempty_targets_against_direct_loss_enumeration(self):
        targets = [frozenset(s) for k in range(1, 4)
                   for s in itertools.combinations("abc", k)]
        for supported in itertools.product(targets, repeat=3):
            q = [{label: 1 / len(s) for label in s} for s in supported]
            sequences = [self.seq] * 3
            for mode, event in (("set_min_cp", lambda c, s: bool(c & s)),
                                ("partial_max_cp", lambda c, s: s <= c)):
                result = calibrate_target(sequences, supported, q, "abc", mode,
                                          alpha=.5, delta=.5)
                # At alpha=.5 with n=3, order statistic is the second smallest.
                expected = next(t for t, c in enumerate(self.seq)
                                if sum(event(c, s) for s in supported) >= 2)
                self.assertEqual(result.index, expected)

    def test_set_min_matches_binary_crc_when_feasible(self):
        sets = [frozenset("a"), frozenset("bc"), frozenset("c")] * 4
        q = [{label: 1 / len(s) for label in s} for s in sets]
        cp = calibrate_target([self.seq] * 12, sets, q, "abc", "set_min_cp", .25, .5)
        crc = calibrate_dual_risk([self.seq] * 12, sets, q, "abc", .25, .5)
        self.assertEqual(cp.index, crc.t_intersection)

    def test_small_n_falls_back_to_full_space(self):
        for mode in ("set_min_cp", "partial_max_cp", "mc_cp"):
            result = calibrate_target([self.seq], [frozenset("a")], [{"a": 1}],
                                      "abc", mode, .01, .01, mc_samples=10)
            self.assertEqual(result.index, 3)

    def test_mc_onehot_labels_reduce_to_single_label_cp_for_m1(self):
        sets = [frozenset(label) for label in "abcc"]
        q = [{next(iter(s)): 1} for s in sets]
        cp = calibrate_target([self.seq] * 4, sets, q, "abc", "set_min_cp", .4, .4)
        mc = calibrate_target([self.seq] * 4, sets, q, "abc", "mc_cp", .4, .4)
        self.assertEqual(cp.index, mc.index)

    def test_mc_sample_rng_does_not_change_global_data_rng(self):
        q = [{"a": .5, "b": .5}] * 20
        args = ([self.seq] * 20, [frozenset("ab")] * 20, q, "abc", "mc_cp", .1, .2)
        a = calibrate_target(*args, mc_samples=10, seed=12, dataset_seed=4)
        b = calibrate_target(*args, mc_samples=10, seed=12, dataset_seed=4)
        self.assertEqual(a, b)
        self.assertEqual(a.internal_level, .1)  # m>1: delta/2, not delta or alpha.

    def test_bad_targets_and_sequences_fail(self):
        for seqs, targets, qs in [
            ([], [], []),
            ([self.seq], [frozenset()], [{"a": 1}]),
            ([self.seq], [frozenset("a")], [{"b": 1}]),
            ([self.seq, self.seq[:2]], [frozenset("a")] * 2, [{"a": 1}] * 2),
            ([(frozenset(), frozenset("b"), frozenset("a"), frozenset("abc"))],
             [frozenset("a")], [{"a": 1}]),
        ]:
            with self.assertRaises(ValueError):
                calibrate_target(seqs, targets, qs, "abc", "set_min_cp", .1, .2)


class MonteCarloQuantileTests(unittest.TestCase):
    def test_exhaustive_scores_against_dependent_pvalue_formula(self):
        # Eq.12: retain score t iff (count(cal_score >= t) + m)/(m*(n+1)) > eta.
        # The selected entry threshold must generate exactly that set, including ties.
        for m in (1, 2):
            n = 2
            for scores in itertools.product((1, 2, 3), repeat=n * m):
                for level in (.1, .25, .5, .75):
                    index = monte_carlo_index(np.array(scores).reshape(n, m), level, 3)
                    for test_score in (1, 2, 3):
                        pvalue = (sum(s >= test_score for s in scores) + m) / (m * (n + 1))
                        self.assertEqual(test_score <= index, pvalue > level,
                                         (scores, level, test_score))

    def test_n_times_m_iid_correction_would_fail(self):
        scores = np.array([[1, 1], [1, 2]])
        self.assertEqual(monte_carlo_index(scores, .4, 3), 2)
        iid_rank = math.ceil((scores.size + 1) * (1 - .4))
        self.assertEqual(np.sort(scores, axis=None)[iid_rank - 1], 1)
