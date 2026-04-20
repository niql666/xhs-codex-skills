---
name: xhs-comment-intelligence
description: Fetch Xiaohongshu note comments and convert them into actionable intelligence: sentiment distribution, high-frequency concern themes, question density, and reply suggestions. Use when users ask for comment analysis, pain-point extraction, FAQ generation, engagement diagnostics, or comment-response planning.
---

# XHS Comment Intelligence

Use this skill to turn raw comment streams into operating insights.

## Workflow

1. Ensure auth:
   `python $CODEX_HOME/skills/xhs-core-auth/scripts/xhs_guard.py --require-auth --json`
2. Fetch and analyze comments:
   `python $CODEX_HOME/skills/xhs-comment-intelligence/scripts/xhs_comment_intel.py --target "<note_url_or_id>" --all`
3. Return:
   - total comments,
   - sentiment buckets,
   - top keywords/themes,
   - suggested reply style and FAQ topics.

## Guardrails

- Keep this skill read-only by default.
- If user asks to auto-reply or bulk-reply, hand off to write skills and request explicit confirmation before any publish action.
- For large notes, cap analysis size with `--max-comments` for fast iteration, then rerun full.

## Example

```bash
python $CODEX_HOME/skills/xhs-comment-intelligence/scripts/xhs_comment_intel.py \
  --target "https://www.xiaohongshu.com/explore/xxxx?xsec_token=yyyy" \
  --all \
  --max-comments 500
```

## Output Contract

- JSON payload with:
  - `summary`,
  - `sentiment`,
  - `keyword_top`,
  - `question_ratio`,
  - `reply_suggestions`.

Use `references/comment-analysis-guidelines.md` when generating human-readable insights from the metrics.
