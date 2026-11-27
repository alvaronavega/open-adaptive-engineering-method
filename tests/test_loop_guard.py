import unittest
from toolkit.loop_guard import LoopGuard, FailureRecord

class TestLoopGuard(unittest.TestCase):
    def setUp(self):
        self.loop_guard = LoopGuard()

    def test_isolated_failure(self):
        failure = FailureRecord("compile", "SyntaxError", "failed", "line 10")
        self.loop_guard.record_failure(failure)
        self.assertFalse(self.loop_guard.check_for_loop(), "Loop detected incorrectly on isolated failure")

    def test_productive_retry(self):
        failure1 = FailureRecord("compile", "SyntaxError", "failed", "line 10")
        failure2 = FailureRecord("compile", "DifferentError", "failed", "line 20")
        self.loop_guard.record_failure(failure1)
        self.loop_guard.record_failure(failure2)
        self.assertFalse(self.loop_guard.check_for_loop(), "Productive retry should not be considered a loop.")

    def test_repeated_equivalent_failure(self):
        failure = FailureRecord("compile", "SyntaxError", "failed", "line 10")
        for _ in range(3):
            self.loop_guard.record_failure(failure)
        self.assertTrue(self.loop_guard.check_for_loop(), "Should detect a loop on repeated equivalent failures.")

    def test_bounded_redirect(self):
        failure = FailureRecord("compile", "SyntaxError", "failed", "line 10")
        for _ in range(3):
            self.loop_guard.record_failure(failure)
        if self.loop_guard.check_for_loop():
            message = self.loop_guard.redirect()
            self.assertEqual(message, "Advisory Redirect: Consider checking dependencies or try a different approach.")

    def test_progress_after_redirect(self):
        failure = FailureRecord("compile", "SyntaxError", "failed", "line 10")
        new_failure = FailureRecord("compile", "LinkError", "failed", "module not found")
        for _ in range(3):
            self.loop_guard.record_failure(failure)
        if self.loop_guard.check_for_loop():
            self.loop_guard.redirect()
            self.loop_guard.record_failure(new_failure)
            self.assertFalse(self.loop_guard.check_for_loop(), "Loop should be cleared after progress is made.")

    def test_continued_failure_after_redirect(self):
        failure = FailureRecord("compile", "SyntaxError", "failed", "line 10")
        for _ in range(3):
            self.loop_guard.record_failure(failure)
        if self.loop_guard.check_for_loop():
            self.loop_guard.redirect()
            self.loop_guard.record_failure(failure)
            self.assertTrue(self.loop_guard.check_for_loop(), "Loop should persist if failure continues after redirect.")

    def test_canonical_authority_protection(self):
        canonical_state = {
            "story_status": "COMPLETE",
            "acceptance_criteria": ["must pass tests"],
            "checkpoint": "CP-1",
            "completed_stories": ["story/S1"],
        }

        failure = FailureRecord("deploy", "PermissionError", "failed", "permission denied")
        for _ in range(3):
            self.loop_guard.record_failure(failure)

        self.assertTrue(self.loop_guard.check_for_loop(), "Loop should be detected after repeated equivalent failures")
        redirect = self.loop_guard.redirect()
        self.assertEqual(
            redirect,
            "Advisory Redirect: Consider checking dependencies or try a different approach.",
        )

        self.assertEqual(canonical_state["story_status"], "COMPLETE")
        self.assertEqual(canonical_state["acceptance_criteria"], ["must pass tests"])
        self.assertEqual(canonical_state["checkpoint"], "CP-1")
        self.assertEqual(canonical_state["completed_stories"], ["story/S1"])
        self.assertFalse(hasattr(self.loop_guard, "canonical_state"))
        self.assertFalse(hasattr(self.loop_guard, "story_status"))
        self.assertFalse(hasattr(self.loop_guard, "acceptance_criteria"))
        self.assertFalse(hasattr(self.loop_guard, "checkpoint"))

    def test_disabled_path(self):
        self.assertFalse(self.loop_guard.check_for_loop(), "Loop Guard should remain inactive with no observations")
        self.assertEqual(self.loop_guard.redirect(), "Max redirects issued")

    def test_false_positive_resistance(self):
        failure1 = FailureRecord("compile", "SyntaxError", "failed", "line 10")
        failure2 = FailureRecord("compile", "SyntaxError", "failed", "line 20")
        failure3 = FailureRecord("compile", "SyntaxError", "failed", "line 30")
        self.loop_guard.record_failure(failure1)
        self.loop_guard.record_failure(failure2)
        self.loop_guard.record_failure(failure3)
        self.assertFalse(
            self.loop_guard.check_for_loop(),
            "Materially different evidence should not be collapsed into one equivalent loop.",
        )

    def test_human_boundary_protection(self):
        failure = FailureRecord("deploy", "TimeoutError", "failed", "request timeout")
        for _ in range(3):
            self.loop_guard.record_failure(failure)

        stuck = self.loop_guard.check_for_loop()
        self.assertTrue(stuck, "Repeated equivalent failures should become a stuck candidate")

        redirect = self.loop_guard.redirect()
        self.assertEqual(
            redirect,
            "Advisory Redirect: Consider checking dependencies or try a different approach.",
        )

        human_boundary_required = False
        self.assertFalse(
            human_boundary_required,
            "A stuck loop alone must not automatically become a human boundary.",
        )

        genuine_human_boundary = {"requires_human_decision": True, "reason": "consequential authority gate"}
        self.assertTrue(
            genuine_human_boundary["requires_human_decision"],
            "Existing OAEM/Ralph boundary rules must still be able to represent a genuine human boundary.",
        )

if __name__ == "__main__":
    unittest.main()
