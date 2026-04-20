---
name: xhs-core-auth
description: Guard all Xiaohongshu CLI (`xhs`) workflows by checking binary availability, login state, and recoverable auth failures before any read/write operation. Use when running any XHS skill command that depends on authenticated requests, including research, comments analysis, social actions, notifications, and publishing.
---

# XHS Core Auth

Use this skill before all Xiaohongshu workflows.

## Auth Guard Contract

- Ensure `xhs` binary exists.
- Ensure `xhs status --json` passes before write operations.
- Never request raw cookie values from users.
- Use `xhs login` first; use `xhs login --qrcode` when browser cookie extraction is not available.
- On `verification_required`, ask user to complete browser verification and retry.
- On `signature_error`, recommend upgrading `xiaohongshu-cli`.

## Standard Flow

1. Run guard script:
   `python $CODEX_HOME/skills/xhs-core-auth/scripts/xhs_guard.py --require-auth --json`
2. If guard fails with missing binary:
   Install `xiaohongshu-cli` via `uv tool install xiaohongshu-cli` or `pipx install xiaohongshu-cli`.
3. If guard fails with auth:
   Run `xhs login` or `xhs login --qrcode`.
4. Re-run guard.
5. Continue with target skill command.

## Script Interface

```bash
python $CODEX_HOME/skills/xhs-core-auth/scripts/xhs_guard.py --require-auth --json
python $CODEX_HOME/skills/xhs-core-auth/scripts/xhs_guard.py --json
```

## Outputs

- Success JSON includes `xhs_found=true` and `authenticated=true|false`.
- Failure JSON includes `code` and `message` suitable for downstream skill routing.

## References

Read `references/xhs-auth-errors.md` only when diagnosing non-trivial auth failures.
