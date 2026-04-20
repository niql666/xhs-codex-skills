# XHS Codex Skills

Codex skill cluster for Xiaohongshu workflows powered by [`xiaohongshu-cli`](https://github.com/jackwener/xiaohongshu-cli).

The cluster provides a thin suite router plus focused child skills for authenticated XHS research, comment intelligence, and image-note publishing.

## Skills

- `xhs-suite`: Entry-point router for end-to-end Xiaohongshu workflows.
- `xhs-core-auth`: Checks `xhs` availability, login state, and recoverable auth failures.
- `xhs-research`: Runs topic, note, feed, hot, user, and trend research through `xhs`.
- `xhs-comment-intelligence`: Fetches and summarizes note comments into audience insights.
- `xhs-publisher`: Drafts, validates, dry-runs, and publishes image-text notes after explicit confirmation.

## Requirements

- Codex with local skills support.
- Python 3.10+.
- `xiaohongshu-cli` installed and available as `xhs`.
- An authenticated Xiaohongshu session via `xhs login`.

Install the CLI with your preferred Python toolchain, for example:

```bash
uv tool install xiaohongshu-cli
```

If `uv` is unavailable:

```bash
python3.12 -m venv .venv
.venv/bin/python -m pip install xiaohongshu-cli
```

## Install Skills

Copy the `skills/` folders into your Codex skills directory:

```bash
mkdir -p "$CODEX_HOME/skills"
cp -R skills/xhs-* "$CODEX_HOME/skills/"
```

If `CODEX_HOME` is not set, Codex commonly uses:

```bash
mkdir -p "$HOME/.codex/skills"
cp -R skills/xhs-* "$HOME/.codex/skills/"
```

Restart or reload Codex so the skill metadata is discovered.

## Usage

Use the suite router for coordinated workflows:

```text
Use $xhs-suite to research "agent智能体应用", analyze comments, draft a post, and prepare publish confirmation.
```

Use focused skills directly for smaller tasks:

```text
Use $xhs-research to scan hot career posts.
Use $xhs-comment-intelligence to analyze comments for this note URL.
Use $xhs-publisher to dry-run this draft with these image paths.
```

## Safety

- The underlying CLI uses reverse-engineered Xiaohongshu API behavior. Use responsibly and expect platform risk controls.
- The publishing skill requires explicit action-time confirmation before posting.
- Do not request or commit raw cookies, session tokens, or private account data.
- Keep requests bounded and serial to reduce risk-control triggers.

## Repository Layout

```text
skills/
  xhs-suite/
  xhs-core-auth/
  xhs-research/
  xhs-comment-intelligence/
  xhs-publisher/
```

Each skill contains its own `SKILL.md`, optional `agents/openai.yaml`, and any supporting scripts or references.

## License

MIT. See [LICENSE](LICENSE).
