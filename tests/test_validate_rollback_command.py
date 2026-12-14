import unittest

from scripts.validate_rollback_command import rollback_command_violations


class RollbackCommandSafetyTests(unittest.TestCase):
    def test_approved_dry_run_command_passes(self):
        command = {'release_id': 'rel-42', 'target_color': 'blue', 'approved': True, 'dry_run': True}
        self.assertEqual((), rollback_command_violations([command]))

    def test_unapproved_live_duplicate_command_fails(self):
        command = {'release_id': 'rel-42', 'target_color': 'red', 'approved': False, 'dry_run': False}
        violations = rollback_command_violations([command, command])
        self.assertIn('command_0:target_color_must_be_blue_or_green', violations)
        self.assertIn('command_0:rollback_must_be_approved', violations)
        self.assertIn('command_0:rollback_must_be_dry_run_before_execution', violations)
        self.assertIn('command_1:release_id_must_be_unique', violations)
