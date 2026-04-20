---
name: xhs-research
description: Research Xiaohongshu topics, notes, users, and trends via `xhs` search/feed/hot/topic commands, then return structured findings for content planning and competitor analysis. Use when users ask for topic discovery, trend scanning, benchmark posts, author discovery, or pre-publish research inputs.
---

# XHS Research

Use this skill for read-only Xiaohongshu research workflows.

## Scope

- Keyword note search.
- Hot/trending category scan.
- Feed sampling for recent content signals.
- Topic and author discovery.
- Structured outputs for downstream drafting skills.

## Workflow

1. Ensure auth via:
   `python $CODEX_HOME/skills/xhs-core-auth/scripts/xhs_guard.py --require-auth --json`
2. Run one research mode:
   `python $CODEX_HOME/skills/xhs-research/scripts/xhs_research.py --mode search --keyword "春招"`
3. Summarize:
   - dominant topics,
   - high-engagement post patterns,
   - reusable angles for next post.
4. Hand results to `$xhs-publisher` for final draft and publishing.

## Script Modes

- `search`: keyword note search.
- `feed`: recommendation feed sample.
- `hot`: hot feed by category.
- `topics`: topic search by keyword.
- `search-user`: user discovery by keyword.

## Example

```bash
python $CODEX_HOME/skills/xhs-research/scripts/xhs_research.py \
  --mode search \
  --keyword "AI 求职" \
  --limit 15
```

## Notes

- Keep requests serial to reduce risk-control triggers.
- Prefer `--limit` control for bounded runs.
- Use `references/research-playbook.md` for reporting templates.
