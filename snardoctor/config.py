"""Parse a bounded, declarative contract; never run project scripts."""
from dataclasses import dataclass
from pathlib import Path
import re
import tomllib

TOOLS = frozenset(("git", "node", "npm", "pnpm", "yarn", "python", "python3", "pip", "docker", "go", "rustc", "cargo", "java", "gcc", "clang", "make", "cmake", "psql", "mysql", "redis-cli", "sqlite3", "dotnet", "php", "ruby"))
ENV_NAME = re.compile(r"[A-Za-z_][A-Za-z0-9_]{0,127}\Z")
SAFE_FILE = re.compile(r"[A-Za-z0-9_.-]{1,128}\Z")


@dataclass(frozen=True)
class Contract:
    tools: tuple[str, ...] = ()
    env: tuple[str, ...] = ()
    files: tuple[str, ...] = ()
    ports: tuple[int, ...] = ()
    services: tuple[int, ...] = ()
    python_min: tuple[int, int] = (3, 11)
    disk_free_mb: int = 0


def load(path: Path) -> Contract:
    with path.open("rb") as stream:
        raw = stream.read(65537)
    if len(raw) > 65536:
        raise ValueError("Contract exceeds 64 KiB")
    data = tomllib.loads(raw.decode("utf-8"))
    if set(data) - {"schema", "requirements"} or type(data.get("schema")) is not int or data["schema"] != 1:
        raise ValueError("Expected schema = 1 and [requirements]")
    req = data.get("requirements", {})
    if not isinstance(req, dict) or set(req) - {"tools", "env", "files", "ports", "services", "python_min", "disk_free_mb"}:
        raise ValueError("Unknown requirements field")

    def items(key, valid):
        value = req.get(key, [])
        if not isinstance(value, list) or len(value) > 50 or not all(valid(x) for x in value):
            raise ValueError("Invalid requirements." + key)
        return tuple(dict.fromkeys(value))

    def port(value):
        return type(value) is int and 1 <= value <= 65535

    def filename(value):
        return isinstance(value, str) and len(value) <= 256 and all(
            SAFE_FILE.fullmatch(part) and part not in (".", "..") for part in value.split("/")
        )

    minimum = req.get("python_min", "3.11")
    if not isinstance(minimum, str) or not re.fullmatch(r"[0-9]{1,2}\.[0-9]{1,2}", minimum):
        raise ValueError("python_min must be major.minor")
    disk = req.get("disk_free_mb", 0)
    if type(disk) is not int or not 0 <= disk <= 10**9:
        raise ValueError("Invalid disk_free_mb")
    return Contract(
        items("tools", lambda x: isinstance(x, str) and x in TOOLS),
        items("env", lambda x: isinstance(x, str) and ENV_NAME.fullmatch(x)),
        items("files", filename), items("ports", port), items("services", port),
        tuple(map(int, minimum.split("."))), disk,
    )
