"""Stable result contract for built-in and community checks."""
from dataclasses import dataclass
from enum import StrEnum


class Status(StrEnum):
    PASS = "PASS"
    FAIL = "FAIL"
    WARN = "WARN"
    SKIP = "SKIP"


@dataclass(frozen=True)
class Result:
    id: str
    category: str
    status: Status
    message: str
    remedy: str = ""
