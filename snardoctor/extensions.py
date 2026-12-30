"""Explicit extension API for trusted Python callers; no auto-loading."""
from collections.abc import Callable, Iterable
from pathlib import Path

from .config import Contract
from .model import Result, Status

Check = Callable[[Path, Contract], Result]


def run_extensions(root: Path, contract: Contract, checks: Iterable[Check]) -> list[Result]:
    """Run caller-selected trusted checks. Callers must review code before use.

    Extensions run in-process with the caller's privileges; this is not a sandbox.
    """
    results = []
    for index, check in enumerate(checks):
        try:
            result = check(root, contract)
            if not isinstance(result, Result):
                raise TypeError("Expected Result")
            results.append(result)
        except Exception:
            results.append(Result(f"extension.{index}", "extension", Status.FAIL, "Extension raised an error"))
    return results
