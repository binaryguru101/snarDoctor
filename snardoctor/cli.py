"""Command-line interface with CI-compatible exit codes."""
import argparse
from pathlib import Path
import sys

from . import __version__
from .checks import run
from .config import Contract, load
from .model import Status
from .report import render


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog="snar", description="Local-first developer environment diagnostics")
    parser.add_argument("--version", action="version", version=__version__)
    sub = parser.add_subparsers(dest="command", required=True)
    doctor = sub.add_parser("doctor", help="Validate a project against its declarative contract")
    doctor.add_argument("--project", type=Path, default=Path.cwd())
    doctor.add_argument("--config", type=Path, help="Explicit TOML onboarding contract")
    doctor.add_argument("--format", choices=("text", "json", "markdown", "html"), default="text")
    doctor.add_argument("--network", action="store_true", help="Opt in to local IPv4 loopback probes")
    doctor.add_argument("--strict", action="store_true", help="Treat skipped/warning checks as failures")
    args = parser.parse_args(argv)
    try:
        root = args.project.resolve(strict=True)
        if not root.is_dir():
            raise ValueError("Project must be a directory")
        config = args.config or root / "snardoctor.toml"
        if args.config is not None or config.exists() or config.is_symlink():
            if not config.is_file() or config.is_symlink():
                raise ValueError("Config must be a regular non-symlink file")
            contract = load(config)
        else:
            contract = Contract()
        results = run(root, contract, args.network)
    except (OSError, ValueError, RuntimeError):
        print("snarDoctor: invalid project, contract, or unavailable system resource; review docs/contract.md", file=sys.stderr)
        return 2
    print(render(results, args.format))
    failed = {Status.FAIL, Status.WARN, Status.SKIP} if args.strict else {Status.FAIL}
    return int(any(r.status in failed for r in results))
