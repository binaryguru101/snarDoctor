# snarDoctor

**Make your project's development prerequisites reproducible.**

snarDoctor is an open-source, local-first CLI for checking whether a workstation is ready to work on a repository. Declare requirements once in `snardoctor.toml`, then validate them on a laptop or in CI.

[![CI](https://github.com/narsimhavenky05/snarDoctor/actions/workflows/ci.yml/badge.svg)](https://github.com/narsimhavenky05/snarDoctor/actions/workflows/ci.yml)
[![License: Apache-2.0](https://img.shields.io/badge/License-Apache--2.0-blue.svg)](LICENSE)

## Get started

Requires Python 3.11+ and Git. There are no third-party **runtime** dependencies. The project is currently an alpha, installable from source; it is not yet published to PyPI.

```sh
git clone https://github.com/narsimhavenky05/snarDoctor.git
cd snarDoctor
python -m snardoctor doctor
python -m pip install .
snar doctor
```

Example (illustrative):

```text
[PASS] system.os: Linux / x86_64
[PASS] system.python: Python 3.12 meets requirement
[PASS] tool.git: git found on PATH
[FAIL] tool.node: node not found on PATH
```

## Define your project's contract

Place `snardoctor.toml` in the root of your project:

```toml
schema = 1
[requirements]
python_min = "3.11"
disk_free_mb = 500
tools = ["git", "node", "npm", "docker"]
env = ["APP_ENV"]
files = ["README.md", "package.json"]
ports = [3000]
services = [5432]
```

```sh
snar doctor --project .
snar doctor --network
snar doctor --format json
snar doctor --format markdown
snar doctor --format html > report.html
snar doctor --network --strict
```

Network probes are opt-in and restrict themselves to IPv4 loopback. A reachable database port is not proof of authentication or database health. The tool checks executable presence, not non-Python runtime versions. No scripts from the project are executed, no packages are installed automatically, and no environment values are included in reports. Review reports before sharing: names of requirements and system information can still be sensitive.

## Implemented in v0.1.0

- OS/architecture, Python version and free disk checks.
- Git, Docker CLI and common language-tool presence checks.
- Required file and environment-variable presence checks.
- Optional local port availability and TCP service reachability.
- Text, JSON, Markdown and standalone HTML output.
- CI exit codes: 0 passing, 1 failed checks (or skipped/warning in strict mode), 2 invalid input.
- A versioned result contract and explicit in-process check extension API.
- Automated tests and Linux, Windows and macOS CI configuration.

## Not yet implemented

Runtime version discovery beyond Python, dependency graph validation, Docker daemon and authenticated database diagnostics, DNS/remote connectivity probes, interactive web dashboard, package registry publication, plugin discovery and signed distribution. See [ROADMAP.md](ROADMAP.md).

## Contribute

Contributors of any experience level are welcome. See [good first issues](https://github.com/narsimhavenky05/snarDoctor/labels/good%20first%20issue), [CONTRIBUTING.md](CONTRIBUTING.md), [architecture](ARCHITECTURE.md), [contract reference](docs/contract.md), and [security policy](SECURITY.md).

```sh
python -m unittest discover -s tests -v
python -m snardoctor doctor --strict
```

Licensed under [Apache 2.0](LICENSE).
