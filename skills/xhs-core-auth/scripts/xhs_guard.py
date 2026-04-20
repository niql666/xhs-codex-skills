#!/usr/bin/env python3
"""Guard checks for xiaohongshu-cli availability and auth state."""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys


def run(cmd: list[str], timeout: int = 60) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        cmd,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=timeout,
        check=False,
    )


def emit(payload: dict, as_json: bool) -> int:
    if as_json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print(payload)
    return int(payload.get("exit_code", 1))


def main() -> int:
    parser = argparse.ArgumentParser(description="Check xhs binary and authentication state.")
    parser.add_argument("--require-auth", action="store_true", help="Fail if session is not authenticated.")
    parser.add_argument("--json", action="store_true", help="Print JSON output.")
    args = parser.parse_args()

    xhs = shutil.which("xhs")
    if not xhs:
        return emit(
            {
                "ok": False,
                "code": "xhs_not_found",
                "message": "Missing `xhs` binary. Install `xiaohongshu-cli` first.",
                "suggested_fix": "uv tool install xiaohongshu-cli",
                "xhs_found": False,
                "authenticated": False,
                "exit_code": 127,
            },
            args.json,
        )

    status = run([xhs, "status", "--json"])
    authenticated = status.returncode == 0

    payload = {
        "ok": authenticated or not args.require_auth,
        "code": "ok" if authenticated else "not_authenticated",
        "message": "Authenticated session is ready." if authenticated else "Authentication required.",
        "xhs_found": True,
        "authenticated": authenticated,
        "status_returncode": status.returncode,
        "status_stdout": status.stdout.strip(),
        "status_stderr": status.stderr.strip(),
        "suggested_fix": "" if authenticated else "Run `xhs login` or `xhs login --qrcode`.",
        "exit_code": 0 if (authenticated or not args.require_auth) else 1,
    }
    return emit(payload, args.json)


if __name__ == "__main__":
    raise SystemExit(main())
