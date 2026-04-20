#!/usr/bin/env python3
"""Validate and publish a Xiaohongshu image note via `xhs post`."""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path


SUPPORTED_IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".gif", ".webp"}


def read_text(value: str | None, file_path: str | None, label: str) -> str:
    if value and file_path:
        raise SystemExit(f"Use either --{label} or --{label}-file, not both.")
    if file_path:
        return Path(file_path).read_text(encoding="utf-8").strip()
    return (value or "").strip()


def validate_images(paths: list[str]) -> list[str]:
    if not paths:
        raise SystemExit("At least one --image path is required.")
    resolved: list[str] = []
    for raw in paths:
        path = Path(raw).expanduser().resolve()
        if not path.is_file():
            raise SystemExit(f"Image file not found: {path}")
        if path.suffix.lower() not in SUPPORTED_IMAGE_EXTS:
            supported = ", ".join(sorted(SUPPORTED_IMAGE_EXTS))
            raise SystemExit(f"Unsupported image format for {path}. Supported: {supported}")
        resolved.append(str(path))
    return resolved


def run_command(cmd: list[str], timeout: int) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        cmd,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=timeout,
        check=False,
    )


def main() -> int:
    parser = argparse.ArgumentParser(description="Publish Xiaohongshu image note via xhs.")
    title_group = parser.add_mutually_exclusive_group(required=True)
    title_group.add_argument("--title", help="Note title")
    title_group.add_argument("--title-file", help="UTF-8 file containing note title")
    body_group = parser.add_mutually_exclusive_group(required=True)
    body_group.add_argument("--body", help="Note body")
    body_group.add_argument("--body-file", help="UTF-8 file containing note body")
    parser.add_argument("--image", action="append", default=[], help="Local image path. Repeat for multiple images.")
    parser.add_argument("--topic", action="append", default=[], help="Topic name. Repeat for multiple topics.")
    parser.add_argument("--private", action="store_true", help="Publish as private note.")
    parser.add_argument("--json", action="store_true", help="Ask xhs for JSON output.")
    parser.add_argument("--dry-run", action="store_true", help="Validate and print the command without publishing.")
    parser.add_argument("--skip-status", action="store_true", help="Skip `xhs status` auth check.")
    parser.add_argument("--timeout", type=int, default=300, help="Publish command timeout in seconds.")
    args = parser.parse_args()

    xhs = shutil.which("xhs")
    if not xhs:
        print(
            "Missing `xhs` binary. Install with `uv tool install xiaohongshu-cli` "
            "or `pipx install xiaohongshu-cli`.",
            file=sys.stderr,
        )
        return 127

    title = read_text(args.title, args.title_file, "title")
    body = read_text(args.body, args.body_file, "body")
    images = validate_images(args.image)

    if not title:
        print("Title cannot be empty.", file=sys.stderr)
        return 2
    if len(title) > 40:
        print("Title is too long; keep it at 40 characters or fewer.", file=sys.stderr)
        return 2
    if not body:
        print("Body cannot be empty.", file=sys.stderr)
        return 2
    if len(args.topic) > 10:
        print("Too many --topic values; Xiaohongshu supports up to 10 topics.", file=sys.stderr)
        return 2

    cmd = [xhs, "post", "--title", title, "--body", body]
    for image in images:
        cmd.extend(["--images", image])
    for topic in args.topic:
        normalized = topic.strip().lstrip("#")
        if normalized:
            cmd.extend(["--topic", normalized])
    if args.private:
        cmd.append("--private")
    if args.json:
        cmd.append("--json")

    preview = {
        "title": title,
        "body": body,
        "images": images,
        "topics": [t.strip().lstrip("#") for t in args.topic if t.strip()],
        "private": bool(args.private),
        "command": cmd,
    }

    if args.dry_run:
        print(json.dumps({"ok": True, "dry_run": True, "payload": preview}, ensure_ascii=False, indent=2))
        return 0

    if not args.skip_status:
        status = run_command([xhs, "status", "--json"], timeout=60)
        if status.returncode != 0:
            print("`xhs status --json` failed; authenticate before publishing.", file=sys.stderr)
            if status.stdout.strip():
                print(status.stdout.strip(), file=sys.stderr)
            if status.stderr.strip():
                print(status.stderr.strip(), file=sys.stderr)
            return status.returncode or 1

    result = run_command(cmd, timeout=max(60, args.timeout))
    if result.stdout:
        print(result.stdout, end="")
    if result.stderr:
        print(result.stderr, end="", file=sys.stderr)
    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())
