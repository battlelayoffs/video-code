"""Fifty requests that really do arrive together."""

import threading
from collections.abc import Callable


def all_at_once(allow: Callable[[str], bool], requests: int = 50) -> int:
    start = threading.Barrier(requests)  # everyone waits for everyone
    answers = []

    def one_request() -> None:
        start.wait()
        answers.append(allow("U1"))

    threads = [threading.Thread(target=one_request) for _ in range(requests)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    return sum(answers)
