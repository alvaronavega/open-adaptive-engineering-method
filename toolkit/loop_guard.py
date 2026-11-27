from typing import Any, Dict, List


class FailureRecord:
    def __init__(self, command: str, error_class: str, result_status: str, error_signature: str):
        self.command = command
        self.error_class = error_class
        self.result_status = result_status
        self.error_signature = error_signature


class LoopGuard:
    MAX_REDIRECTS_PER_LOOP = 1

    def __init__(self):
        self.failure_log: List[FailureRecord] = []
        self.redirects_count = 0

    def record_failure(self, failure: FailureRecord):
        self.failure_log.append(failure)

    def check_for_loop(self) -> bool:
        if len(self.failure_log) < 3:
            return False

        last_three = self.failure_log[-3:]
        first, second, third = last_three

        is_stuck = all(
            first.command == f.command
            and first.error_class == f.error_class
            and first.result_status == f.result_status
            and first.error_signature == f.error_signature
            for f in (second, third)
        )

        return is_stuck

    def redirect(self) -> str:
        if self.redirects_count < self.MAX_REDIRECTS_PER_LOOP and self.check_for_loop():
            self.redirects_count += 1
            return "Advisory Redirect: Consider checking dependencies or try a different approach."
        return "Max redirects issued"
