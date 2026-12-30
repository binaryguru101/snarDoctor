"""Safe report formats with no environment values or executable paths."""
from dataclasses import asdict
import html
import json

from .model import Result


def render(results: list[Result], format_: str) -> str:
    if format_ == "json":
        return json.dumps({"schema": 1, "results": [asdict(r) for r in results]}, indent=2)
    if format_ == "html":
        rows = "".join("<tr>" + "".join(f"<td>{html.escape(str(value))}</td>" for value in
            (r.status, r.id, r.message, r.remedy)) + "</tr>" for r in results)
        return ('<!doctype html><html lang="en"><meta charset="utf-8"><title>snarDoctor report</title>'
                '<h1>snarDoctor report</h1><table><thead><tr><th>Status</th><th>Check</th><th>Message</th><th>Remedy</th></tr></thead>'
                '<tbody>' + rows + '</tbody></table></html>')
    if format_ == "markdown":
        def escape(value):
            return str(value).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("|", "&#124;").replace("\n", " ").replace("\r", " ")
        return "# snarDoctor report\n\n| Status | Check | Message | Remedy |\n|---|---|---|---|\n" + "\n".join(
            "| " + " | ".join(escape(v) for v in (r.status, r.id, r.message, r.remedy)) + " |" for r in results)
    return "\n".join(f"[{r.status:4}] {r.id}: {r.message}" + (f" — {r.remedy}" if r.remedy else "") for r in results)
