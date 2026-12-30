# Security policy

snarDoctor is alpha software. The latest main branch is the current maintained version; no response-time guarantee applies.

Please do not post exploitation details, credentials or private reports in a public issue. Use GitHub private vulnerability reporting if available, or contact the maintainer privately via a method listed on their profile. If neither is available, open a public issue only requesting a private reporting channel without details.

Include affected version, reproduction steps using synthetic data, impact and possible remediation. Avoid real secrets.

Design principles: no remote telemetry, no project-script execution, no automatic installations, strict bounded declarative configuration, local-only opt-in TCP probes, and no raw environment values in reports. This is not a full security audit; PATH entries and system data may be unreliable, and trusted extension code has the caller's privileges. Review generated reports prior to sharing.
