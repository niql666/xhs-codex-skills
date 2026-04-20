# XHS Agent Skills

[中文文档](README.zh-CN.md)

Portable agent skill cluster for Xiaohongshu workflows powered by [`xiaohongshu-cli`](https://github.com/jackwener/xiaohongshu-cli).

The cluster provides a thin suite router plus focused child skills for authenticated XHS research, comment intelligence, and image-note publishing. The source skills use plain `SKILL.md` directories so they can be installed into Codex, Claude Code, OpenCLI/OpenClaw-style runtimes, and other agents that support skill-style instructions.

## What This Skill Cluster Does

This repository teaches an agent how to operate a Xiaohongshu workflow through the local `xhs` CLI:

- Check whether `xhs` is installed and authenticated before doing any work.
- Research Xiaohongshu keywords, notes, hot feeds, topics, users, and trend signals.
- Analyze comments for audience questions, sentiment, repeated keywords, and reply angles.
- Turn research into publish-ready image-note drafts.
- Validate title, body, local images, topics, and privacy mode before publishing.
- Require explicit confirmation before any write action such as publishing, commenting, liking, following, or deleting.

The skills do not contain a Xiaohongshu API client. They orchestrate [`xiaohongshu-cli`](https://github.com/jackwener/xiaohongshu-cli), which must be installed separately.

## Skills

- `xhs-suite`: Entry-point router for end-to-end Xiaohongshu workflows.
- `xhs-core-auth`: Checks `xhs` availability, login state, and recoverable auth failures.
- `xhs-research`: Runs topic, note, feed, hot, user, and trend research through `xhs`.
- `xhs-comment-intelligence`: Fetches and summarizes note comments into audience insights.
- `xhs-publisher`: Drafts, validates, dry-runs, and publishes image-text notes after explicit confirmation.

## Typical Workflows

End-to-end content workflow:

```text
research topic -> select high-signal note -> analyze comments -> generate draft -> validate assets -> dry-run -> publish confirmation -> publish
```

Read-only research workflow:

```text
auth check -> keyword/topic/hot search -> summarize content patterns -> suggest angles
```

Comment intelligence workflow:

```text
auth check -> fetch note comments -> summarize questions, sentiment, keywords, and reply suggestions
```

Publishing workflow:

```text
auth check -> validate title/body/images/topics -> dry-run -> show final payload -> wait for explicit confirmation -> publish
```

## Requirements

- An agent runtime with local skills or markdown instruction support.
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

Verify the CLI:

```bash
xhs --help
xhs login
xhs status --json
```

## Install Skills

Use the installer for supported platforms:

```bash
./scripts/install.sh codex
./scripts/install.sh claude
./scripts/install.sh opencli
./scripts/install.sh openclaw
```

Install into a custom destination:

```bash
./scripts/install.sh generic /path/to/agent/skills
```

The installer copies every `skills/xhs-*` folder into the selected skills directory.

### Manual Install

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

For other agents, copy `skills/xhs-*` into that agent's local skills directory. See [docs/compatibility.md](docs/compatibility.md) for tested targets and conventions.

## Quick Start

After installing the skills and logging in with `xhs`, ask your agent to use the suite router:

```text
Use $xhs-suite to research "agent智能体应用", analyze comments from one high-signal note, draft a Xiaohongshu post, and prepare a publish confirmation payload.
```

The expected agent behavior is:

1. Run the auth guard first.
2. Research the topic through `xhs`.
3. Pick a note for comment analysis when available.
4. Generate a title, body, topics, and required image guidance.
5. Run a dry-run before publish.
6. Ask for explicit confirmation before any real write action.

## Usage Examples

Coordinate the full workflow:

```text
Use $xhs-suite to research "agent智能体应用", analyze comments, draft a post, and prepare publish confirmation.
```

Run research only:

```text
Use $xhs-research to scan hot career posts.
Use $xhs-research to search topics related to "AI自动化".
Use $xhs-research to find benchmark posts for "小红书运营".
```

Analyze comments:

```text
Use $xhs-comment-intelligence to analyze comments for this note URL.
Extract common questions and turn them into an FAQ outline.
```

Prepare publishing:

```text
Use $xhs-publisher to dry-run this draft with these image paths.
Use $xhs-publisher to publish this note only after I confirm the final payload.
```

## CLI Wrapper Examples

The bundled scripts can also be run directly by an agent or a human.

Auth guard:

```bash
python "$HOME/.codex/skills/xhs-core-auth/scripts/xhs_guard.py" --require-auth --json
```

Keyword research:

```bash
python "$HOME/.codex/skills/xhs-research/scripts/xhs_research.py" \
  --mode search \
  --keyword "AI自动化" \
  --limit 10
```

Comment analysis:

```bash
python "$HOME/.codex/skills/xhs-comment-intelligence/scripts/xhs_comment_intel.py" \
  --target "https://www.xiaohongshu.com/explore/xxxx" \
  --max-comments 100
```

Publish dry-run:

```bash
python "$HOME/.codex/skills/xhs-publisher/scripts/publish_xhs_note.py" \
  --title-file /absolute/path/title.txt \
  --body-file /absolute/path/body.txt \
  --image /absolute/path/cover.png \
  --topic "AI工具" \
  --topic "小红书运营" \
  --dry-run \
  --json
```

For Claude Code, OpenCLI, OpenClaw, or custom installs, replace `$HOME/.codex/skills` with the directory used by `scripts/install.sh`.

## Skill Outputs

- `xhs-core-auth` returns whether `xhs` exists, whether the account is authenticated, and a recovery suggestion when blocked.
- `xhs-research` returns JSON from `xhs` search/feed/hot/topic/user commands and asks the agent to summarize patterns.
- `xhs-comment-intelligence` returns total comments, question ratio, sentiment buckets, top keywords, and reply suggestions.
- `xhs-publisher` returns a dry-run payload or publish result, including title, body, image paths, topics, privacy mode, and the final `xhs post` command shape.

## Publishing Contract

Publishing is a third-party representational action, so the publisher skill must follow this contract:

- Never publish without at least one valid local image.
- Never publish without an immediate explicit user confirmation.
- Always show the final title, body, image paths, topics, and privacy mode before publishing.
- Prefer `--dry-run` first.
- Stop and report auth or rate-control failures instead of retrying aggressively.

Example confirmation language:

```text
Confirm publish this public note.
Confirm publish this private note.
```

## Safety

- The underlying CLI uses reverse-engineered Xiaohongshu API behavior. Use responsibly and expect platform risk controls.
- The publishing skill requires explicit action-time confirmation before posting.
- Do not request or commit raw cookies, session tokens, or private account data.
- Keep requests bounded and serial to reduce risk-control triggers.
- Respect Xiaohongshu terms, local laws, and creator/community norms.

## Repository Layout

```text
AGENTS.md
agent-skills.json
docs/
  compatibility.md
scripts/
  install.sh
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
