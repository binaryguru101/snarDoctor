# Contract reference (schema 1)

Use UTF-8 TOML (maximum 64 KiB). The default file is snardoctor.toml in the selected project; use --config to select a different file. It must be a regular non-symlink file. Unknown keys or invalid values are rejected.

| Key in [requirements] | Type | Default |
| --- | --- | --- |
| python_min | major.minor string | 3.11 |
| disk_free_mb | nonnegative integer (MiB) | 0 |
| tools | list of supported tool names | [] |
| env | list of valid environment variable names | [] |
| files | list of project-relative file paths | [] |
| ports | list of IPv4 loopback TCP ports to bind | [] |
| services | list of IPv4 loopback TCP ports to connect to | [] |

Lists are bounded to 50 entries and deduplicated. File paths use slash separators, no absolute paths or traversal. Paths outside the project are not accepted by checks. Allowed executable names are defined in config.py. No executable commands or custom network hosts can be declared.

Port/service probes require --network, and report SKIP otherwise. Bind checks are snapshots, not port reservations. TCP checks do not authenticate; they may generate a local connection log. Strict mode treats skipped checks as failures.

Reports use schema 1. Every result has id, category, status, message and remedy. Review reports before sharing.
