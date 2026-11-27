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

if __name__ == '__main__':
    unittest.main()
