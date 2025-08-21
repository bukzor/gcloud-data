#!/usr/bin/env python3
from __future__ import annotations

FORMATS = (
    "config",
    "csv",
    "default",
    "diff",
    "disable",
    "flattened",
    "get",
    "json",
    "list",
    "multi",
    "none",
    "object",
    "table",
    "text",
    "value",
    "yaml",
)

Cmd = tuple[str, ...]
CMD: Cmd = (
    "gcloud",
    "resource-manager",
    "folders",
    "list",
    "--organization",
    "\$GOOGLE_CLOUD_ORGANIZATION",
    "--format",
)


def xtrace(cmd: Cmd):
    import shlex
    import sys

    print(f"+ {shlex.join(cmd)}", file=sys.stderr)


def run(cmd: Cmd):
    xtrace(cmd)

    from subprocess import run

    run(cmd)


for format in FORMATS:
    cmd: list[str] = list(CMD)
    cmd.append(f"{format}(.:format=json)")
    run(tuple(cmd))
