import unittest
from datetime import datetime, timezone

from scripts.validate_promotion_probe_consistency import promotion_probe_consistency_violations

NOW = datetime(2026, 10, 19, 12, tzinfo=timezone.utc)


class PromotionProbeConsistencyTests(unittest.TestCase):
    def test_matching_recent_blue_green_probes_pass(self):
        probes = [
            {'color': 'blue', 'release_id': 'rel-42', 'status_code': 200, 'observed_at': '2026-10-19T11:59:00Z'},
            {'color': 'green', 'release_id': 'rel-42', 'status_code': 204, 'observed_at': '2026-10-19T11:59:30Z'},
        ]
        self.assertEqual((), promotion_probe_consistency_violations(probes, expected_release='rel-42', now=NOW))

    def test_mismatched_stale_and_duplicate_probes_fail(self):
        probe = {'color': 'blue', 'release_id': 'old', 'status_code': 500, 'observed_at': '2025-01-01T00:00:00Z'}
        violations = promotion_probe_consistency_violations([probe, probe], expected_release='rel-42', now=NOW)
        self.assertIn('probe_0:release_id_must_match_expected_release', violations)
        self.assertIn('probe_0:status_code_must_be_success', violations)
        self.assertIn('probe_0:observation_is_invalid_stale_or_future_dated', violations)
        self.assertIn('probe_1:color_must_be_unique', violations)

    def test_invalid_policy_fails_fast(self):
        with self.assertRaises(ValueError):
            promotion_probe_consistency_violations([], expected_release='', now=NOW)
