# XHS Auth Error Playbook

Use this map for deterministic recovery:

- `xhs_not_found`
  - Cause: `xhs` binary not installed or not on `PATH`.
  - Fix: `uv tool install xiaohongshu-cli` (or `pipx install xiaohongshu-cli`).

- `not_authenticated`
  - Cause: cookies missing/expired.
  - Fix: `xhs login`; if browser extraction fails, use `xhs login --qrcode`.

- `verification_required`
  - Cause: captcha or risk verification.
  - Fix: user completes verification in browser, then rerun command.

- `signature_error`
  - Cause: signing path outdated.
  - Fix: upgrade client (`uv tool upgrade xiaohongshu-cli`).

- `ip_blocked`
  - Cause: temporary anti-abuse control.
  - Fix: slow down requests, switch network, retry later.
