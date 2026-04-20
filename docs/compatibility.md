# Agent Compatibility

This repository keeps `skills/` as the single source of truth. Each skill is a directory with a `SKILL.md` file, optional `agents/openai.yaml`, and optional scripts/references. Platform adapters should install or copy these directories rather than rewrite them.

## Compatibility Matrix

| Runtime | Status | Install target | Notes |
| --- | --- | --- | --- |
| Codex | Supported | `$CODEX_HOME/skills` or `~/.codex/skills` | Uses `SKILL.md` frontmatter and `agents/openai.yaml` metadata. |
| Claude Code | Supported | `~/.claude/skills` | Uses the same `SKILL.md` directories. Ignore `agents/openai.yaml` if unsupported. |
| OpenCLI-style runtimes | Best effort | `~/.opencli/skills` or custom | Uses the same `SKILL.md` directories. Treat this as a generic skill-pack target unless the runtime defines stricter metadata. |
| OpenClaw | Supported | `~/.openclaw/skills`, `~/.agents/skills`, or project `skills/` | Uses the same `SKILL.md` directories. Project-local install is useful for repository-specific agents. |
| Generic SKILL.md agents | Best effort | Custom | Use `./scripts/install.sh generic /path/to/skills`. |

## Design Rules

- Keep all operational instructions in `skills/*/SKILL.md`.
- Keep deterministic logic in `skills/*/scripts`.
- Keep long guidance in `skills/*/references`.
- Avoid platform-specific syntax inside `SKILL.md` unless it is harmless for other agents.
- Prefer a thin router skill (`xhs-suite`) over duplicating workflows in every platform.

## Install Examples

Codex:

```bash
./scripts/install.sh codex
```

Claude Code:

```bash
./scripts/install.sh claude
```

OpenCLI-style user-level:

```bash
./scripts/install.sh opencli
```

OpenClaw user-level:

```bash
./scripts/install.sh openclaw
```

OpenClaw project-local:

```bash
./scripts/install.sh openclaw-project /path/to/project
```

Generic:

```bash
./scripts/install.sh generic /absolute/path/to/skills
```

## Runtime Requirements

All agents still need the same local runtime:

- Python 3.10+.
- `xhs` from `xiaohongshu-cli` on `PATH`.
- Login state via `xhs login`.

The skills intentionally do not contain cookies or tokens. Agents should call `$xhs-core-auth` or the equivalent child skill first and stop on auth failures.
