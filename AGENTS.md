# Repository Agent Guide

This repository packages Xiaohongshu skills for multiple agent runtimes.

## Source of Truth

- `skills/` contains portable `SKILL.md` skills and must remain the canonical source.
- `scripts/install.sh` is the platform adapter and should copy skills without rewriting them.
- `docs/compatibility.md` documents runtime-specific install paths and constraints.

## Validation

Run script syntax and Python checks before publishing changes:

```bash
bash -n scripts/install.sh
python3 -m py_compile \
  skills/xhs-core-auth/scripts/xhs_guard.py \
  skills/xhs-research/scripts/xhs_research.py \
  skills/xhs-comment-intelligence/scripts/xhs_comment_intel.py \
  skills/xhs-publisher/scripts/publish_xhs_note.py
```

Scan for private data before commits:

```bash
rg -n "cookie|Cookie|xsec_token=|/Users/|red_id|session" .
```
