#!/usr/bin/env python3
"""Structured research wrapper for xiaohongshu-cli."""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys


HOT_CATEGORIES = {
    "fashion",
    "food",
    "cosmetics",
    "movie",
    "career",
    "love",
    "home",
    "gaming",
    "travel",
    "fitness",
}


def run(cmd: list[str], timeout: int = 180) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        cmd,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=timeout,
        check=False,
    )


def load_xhs_json(cmd: list[str]) -> dict:
    result = run(cmd)
    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip() or result.stdout.strip() or "xhs command failed")
    try:
        payload = json.loads(result.stdout or "{}")
    except json.JSONDecodeError as exc:
        raise RuntimeError("xhs output is not valid JSON") from exc
    return payload


def main() -> int:
    parser = argparse.ArgumentParser(description="Run XHS research modes with structured output.")
    parser.add_argument("--mode", required=True, choices=["search", "feed", "hot", "topics", "search-user"])
    parser.add_argument("--keyword", default="", help="Keyword for search/topics/search-user.")
    parser.add_argument("--category", default="food", help="Category for hot mode.")
    parser.add_argument("--limit", type=int, default=20, help="Max items to keep in output.")
    parser.add_argument("--json", action="store_true", help="Reserved for compatibility, JSON is always emitted.")
    args = parser.parse_args()

    xhs = shutil.which("xhs")
    if not xhs:
        print(
            json.dumps(
                {"ok": False, "code": "xhs_not_found", "message": "Install xiaohongshu-cli first."},
                ensure_ascii=False,
                indent=2,
            )
        )
        return 127

    if args.mode in {"search", "topics", "search-user"} and not args.keyword.strip():
        print(json.dumps({"ok": False, "code": "missing_keyword", "message": "--keyword is required."}, ensure_ascii=False, indent=2))
        return 2

    if args.mode == "hot" and args.category not in HOT_CATEGORIES:
        print(
            json.dumps(
                {"ok": False, "code": "invalid_category", "message": f"Unsupported category: {args.category}"},
                ensure_ascii=False,
                indent=2,
            )
        )
        return 2

    base_cmd = [xhs]
    if args.mode == "search":
        base_cmd.extend(["search", args.keyword.strip(), "--json"])
    elif args.mode == "feed":
        base_cmd.extend(["feed", "--json"])
    elif args.mode == "hot":
        base_cmd.extend(["hot", "--category", args.category, "--json"])
    elif args.mode == "topics":
        base_cmd.extend(["topics", args.keyword.strip(), "--json"])
    else:
        base_cmd.extend(["search-user", args.keyword.strip(), "--json"])

    try:
        payload = load_xhs_json(base_cmd)
    except RuntimeError as exc:
        print(json.dumps({"ok": False, "code": "xhs_command_failed", "message": str(exc)}, ensure_ascii=False, indent=2))
        return 1

    data = payload.get("data", payload)
    items = data.get("items")
    if isinstance(items, list):
        data["items"] = items[: max(1, args.limit)]

    output = {
        "ok": True,
        "mode": args.mode,
        "keyword": args.keyword.strip(),
        "category": args.category if args.mode == "hot" else "",
        "limit": args.limit,
        "result": data,
    }
    print(json.dumps(output, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
