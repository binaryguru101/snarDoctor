# Architecture

The CLI validates a declarative TOML schema, constructs an immutable Contract, runs independent read-only checks and renders a stable list of Results.

```mermaid
flowchart LR
    A[CLI] --> B[Contract validation]
    B --> C[Diagnostics engine]
    C --> D[Typed results]
    D --> E[Text / JSON / Markdown / HTML]
```

- config.py: bounded parser and allowlists, no project execution.
- checks.py: operating system, project, environment, runtime and optional loopback checks.
- model.py: immutable result/status contract.
- extensions.py: explicit trusted Python extension API, no automatic discovery.
- report.py: format conversion, HTML escaping.
- cli.py: command parsing, stable exit codes.

Trust boundary: repository TOML is untrusted data. Only installed Python code that is explicitly selected by a caller can implement executable check extensions. Avoid reading secrets, invoking shell commands, or making remote connections. Local TCP probes are explicitly opt-in. Do not assume a trusted repository merely because it is on GitHub.

Future extensions must document side effects, permissions, redaction and timeouts. The JSON schema is versioned separately from package releases.
