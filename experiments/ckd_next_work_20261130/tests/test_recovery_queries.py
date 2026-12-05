from __future__ import annotations

import csv
import json
import sys
import tempfile
import unittest
from fractions import Fraction
from pathlib import Path

import mpmath as mp

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import recovery_queries as rq


class RecoveryQueryTests(unittest.TestCase):
    def test_physical_slots_and_frozen_exponential_order(self):
        with mp.workdps(rq.REFERENCE_DPS):
            target = (mp.mpf(0), -mp.mpf(1))
            history, labels, native_next = rq.physical_orbit(target, (mp.mpf(1), mp.mpf(0)), 4)
            assert tuple(history) == rq.AXES
            assert tuple(labels) == rq.LABELS
            assert native_next == rq.AXES[0]
            assert rq.source_fit(history, labels) == target
            plus = (mp.mpf(0), mp.mpf("1.5"))
            minus = (mp.mpf(0), mp.mpf("-1.5"))
            weights = rq.fock_weights(history, labels)
            initial = tuple(weights)
            first_plus = rq.fock_evaluate(weights, plus)
            first_minus = rq.fock_evaluate(weights, minus)
            assert rq.fock_evaluate(weights, minus) == first_minus
            assert rq.fock_evaluate(weights, plus) == first_plus
            assert weights == initial
            radius = Fraction(3, 2)
            n4 = dict(rq.coefficients_through(4))[4]
            forward = rq.query_intervals(n4, radius)
            reversed_query = rq.query_intervals(n4, -radius)
            assert forward[0] == reversed_query[1]
            assert forward[1] == reversed_query[0]
            assert forward[2] == -reversed_query[2]
            assert forward[2].contains_mp((first_plus - first_minus) / 2)
            # An actual reversal of training order changes the N=4 snapshot.
            reverse = rq.fock_weights(history[::-1], labels[::-1])
            reverse_plus = rq.fock_evaluate(reverse, plus)
            assert abs(first_plus - reverse_plus) > mp.mpf("0.1")
            nonchronological = (0, 2, 1, 3)
            swapped = rq.fock_weights([history[i] for i in nonchronological],
                                      [labels[i] for i in nonchronological])
            swapped_difference = rq.fock_evaluate(swapped, plus) - rq.fock_evaluate(swapped, minus)
            assert abs((first_plus - first_minus - swapped_difference) / 2) > mp.mpf("0.1")


    def test_all_n_interval_tail_boundary_and_controls(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        tmp_path = Path(temporary.name)
        summary = rq.run({"mode": "primary", "device": "cpu"}, tmp_path, tmp_path)
        assert summary["planned"] == summary["completed"] == 800
        assert summary["failed"] == summary["not_run"] == 0
        with (tmp_path / "tables/n1_probe_intervals.csv").open() as handle:
            probes = list(csv.DictReader(handle))
        assert len(probes) == 180
        checks = [p for p in probes if p["metric"] == "signed_half_difference_error"]
        assert len(checks) == 45
        assert all(Fraction(p["value"]) == 0 for p in checks if p["method"] != "exponential_source")
        assert all(Fraction(p["lower"]) > 0 for p in checks
                   if p["radius"] == "1/2" and p["method"] == "exponential_source")
        assert all(Fraction(p["upper"]) < 0 for p in checks
                   if p["radius"] == "3/2" and p["method"] == "exponential_source")
        audit = json.loads((tmp_path / "verification/n1_certificate.json").read_text())
        all_n = audit["all_N_off_shell"]
        assert all_n["finite_range"] == [4, 511]
        assert all_n["tail_start"] == 512
        assert all_n["period_residues_certified"] == [0, 1, 2, 3]
        assert all_n["finite_count_per_radius"] == 508
        assert Fraction(all_n["radii"]["1/2"]["tail_lower"]) > Fraction(39, 1000)
        assert Fraction(all_n["radii"]["3/2"]["tail_lower"]) > Fraction(33, 500)
        assert all(row["in_all_intervals"] for row in audit["probe_audit"])


    def test_rank_one_structure_and_r1_fixed_replay_budget(self):
        with mp.workdps(rq.REFERENCE_DPS):
            rows, audit = rq.recovery_rows((2, 32), enable_replay=True)
        proper = [r for r in rows if r["system_id"] == "common_proper" and r["N"] == 2
                  and r["metric"] == "frobenius_error"]
        assert {r["history_numeric_rank"] for r in proper} == {1}
        assert {r["history_condition"] for r in proper} == {"inf"}
        by_method = {r["method"]: Fraction(r["value"]) for r in proper}
        assert Fraction(39, 100) < by_method["linear_source"] < Fraction(41, 100)
        assert by_method["ols_min_norm"] == by_method["linear_source"]
        assert by_method["known_structure_batch"] == 0
        for system in ("r1_rho_02", "r1_rho_08"):
            replay = [r for r in rows if r["system_id"] == system and r["N"] == 32
                      and r["method"] == "linear_source" and r["metric"] == "frobenius_error"]
            by_arm = {r["comparison_arm"]: r for r in replay}
            early, late = by_arm["early"], by_arm["late"]
            assert all(r["extra_updates"] == 32 and r["new_observations"] == 0 for r in (early, late))
            assert early["replay_row_order"].split(",") == ["1", "2"] * 16
            assert late["replay_row_order"].split(",") == ["31", "32"] * 16
            assert Fraction(early["value"]) < Fraction(late["value"]) / 2
        assert max(abs(Fraction(r["pythagorean_residual"])) for r in audit) < Fraction("1e-108")
