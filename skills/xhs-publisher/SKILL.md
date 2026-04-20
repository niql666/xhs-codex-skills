---
name: xhs-publisher
description: Draft, refine, validate, and publish Xiaohongshu image-text notes via `xhs post`. Use when users ask to publish or schedule a final XHS post draft with local images, hashtags, privacy mode, and explicit action-time confirmation.
---

# XHS Publisher

Use this skill for direct posting workflows.

## Guardrails

- Always confirm the exact final payload before publish:
  title, body, image paths, topic list, privacy mode.
- Never publish without at least one valid local image.
- Treat publish as third-party representational action; confirm immediately before command execution.
- Ensure auth with `$xhs-core-auth` before publishing.

## Workflow

1. Generate draft text and hashtags.
2. Resolve and validate local image paths.
3. Run auth guard:
   `python $CODEX_HOME/skills/xhs-core-auth/scripts/xhs_guard.py --require-auth --json`
4. Show final publish payload and ask for explicit approval.
5. Publish via wrapper:
   `python $CODEX_HOME/skills/xhs-publisher/scripts/publish_xhs_note.py ...`
6. Return structured success/failure output.

## Wrapper Command

```bash
python $CODEX_HOME/skills/xhs-publisher/scripts/publish_xhs_note.py \
  --title-file /absolute/path/title.txt \
  --body-file /absolute/path/body.txt \
  --image /absolute/path/1.jpg \
  --image /absolute/path/2.png \
  --topic 求职 \
  --topic 面试 \
  --json
```

Dry run for verification:

```bash
python $CODEX_HOME/skills/xhs-publisher/scripts/publish_xhs_note.py \
  --title "标题" \
  --body "正文 #话题" \
  --image /absolute/path/image.jpg \
  --dry-run
```

## Reference

Read `references/publish-guidelines.md` only for quality rubric and edge-case handling.
