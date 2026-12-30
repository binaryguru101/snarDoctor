# Write a check

A community check accepts a project Path and Contract, and returns a Result. For example:

```python
from snardoctor.model import Result, Status
from snardoctor.extensions import run_extensions
from snardoctor.config import Contract
from pathlib import Path

def check(root, contract):
    ok = (root / "README.md").is_file()
    return Result("example.readme", "project", Status.PASS if ok else Status.FAIL,
                  "README exists" if ok else "README missing")

print(run_extensions(Path.cwd(), Contract(), [check]))
```

Only trusted caller-selected Python code may be executed. This API is not a sandbox and is not currently loaded from CLI configuration. Keep checks independent, deterministic where possible, and free of secret values. Test both positive and negative cases.
