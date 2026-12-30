"""Read-only built-ins; no shell commands, no remote network probes."""
import os
from pathlib import Path
import platform
import shutil
import socket
import sys

from .config import Contract
from .model import Result, Status


def run(root: Path, contract: Contract, network: bool = False) -> list[Result]:
    results: list[Result] = []

    def add(id_, category, ok, good, bad, remedy=""):
        results.append(Result(id_, category, Status.PASS if ok else Status.FAIL, good if ok else bad, "" if ok else remedy))

    results.append(Result("system.os", "system", Status.PASS, f"{platform.system()} / {platform.machine()}"))
    add("system.python", "runtime", sys.version_info[:2] >= contract.python_min,
        f"Python {platform.python_version()} meets requirement", "Python version below required minimum",
        f"Install Python {'.'.join(map(str, contract.python_min))} or newer.")
    free = shutil.disk_usage(root).free // (1024 * 1024)
    add("system.disk", "system", free >= contract.disk_free_mb,
        f"{free} MiB free", f"Only {free} MiB free", "Free disk space.")
    for tool in contract.tools:
        category = "git" if tool == "git" else "docker" if tool == "docker" else "runtime"
        add(f"tool.{tool}", category, shutil.which(tool) is not None,
            f"{tool} found on PATH", f"{tool} not found on PATH", f"Install {tool} from a trusted source and check PATH.")
    for name in contract.env:
        # Deliberately report only the variable name, never its value.
        add(f"env.{name}", "environment", bool(os.environ.get(name)), "Variable is set",
            "Variable is missing or empty", "Set the required environment variable locally.")
    for relative in contract.files:
        path = root / relative
        # Do not follow symlinks out of the project.
        try:
            resolved = path.resolve(strict=True)
            present = resolved.is_relative_to(root) and resolved.is_file()
        except (OSError, RuntimeError):
            present = False
        add(f"file.{relative}", "project", present, "Required file exists", "Required file missing or outside project", "Check the project setup instructions.")
    for port in contract.ports:
        if not network:
            results.append(Result(f"port.{port}", "network", Status.SKIP, "Loopback bind probe disabled; use --network"))
            continue
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
                if hasattr(socket, "SO_EXCLUSIVEADDRUSE"):
                    sock.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
                sock.bind(("127.0.0.1", port))
            free_port = True
        except OSError:
            free_port = False
        add(f"port.{port}", "network", free_port, "IPv4 loopback port can be bound",
            "IPv4 loopback port cannot be bound", "Check whether another application uses the port or permissions restrict it.")
    for port in contract.services:
        if not network:
            results.append(Result(f"service.{port}", "service", Status.SKIP, "Loopback connection probe disabled; use --network"))
            continue
        try:
            with socket.create_connection(("127.0.0.1", port), timeout=0.5):
                reachable = True
        except OSError:
            reachable = False
        add(f"service.{port}", "service", reachable, "TCP endpoint reachable (not authenticated)",
            "TCP endpoint unreachable", "Start the expected local service and check its port.")
    return results
