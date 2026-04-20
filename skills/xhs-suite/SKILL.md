---
name: xhs-suite
description: Entry-point router for the Xiaohongshu skill cluster. Use when users ask for an end-to-end XHS workflow, need help choosing between XHS skills, or want coordinated research, comment analysis, drafting, publishing, and auth handling through the xhs CLI.
---

# XHS Suite

Use this skill as the thin orchestration layer for the Xiaohongshu skill cluster. It should route work to child skills instead of duplicating their detailed workflows.

## Child Skills

- `$xhs-core-auth`: required guard before any authenticated read or write operation.
- `$xhs-research`: topic, note, feed, hot, user, and trend research.
- `$xhs-comment-intelligence`: comment fetching, sentiment, question density, pain points, and reply planning.
- `$xhs-publisher`: draft validation, image note publishing, privacy mode, and explicit publish confirmation.

## Routing

- Auth or login state: use `$xhs-core-auth`.
- Topic discovery, competitor posts, trend scan, or benchmark notes: use `$xhs-core-auth`, then `$xhs-research`.
- Comment analysis, FAQ extraction, audience concerns, or reply strategy: use `$xhs-core-auth`, then `$xhs-comment-intelligence`.
- Draft generation, asset validation, dry-run, or publish: use `$xhs-core-auth`, then `$xhs-publisher`.
- End-to-end content workflow: use `$xhs-core-auth` -> `$xhs-research` -> `$xhs-comment-intelligence` when a target note is available -> `$xhs-publisher`.

## Safety Rules

- Never publish, comment, reply, like, favorite, follow, unfollow, or delete without explicit action-time confirmation.
- Publishing requires at least one valid local image and a final payload review: title, body, images, topics, and privacy mode.
- Prefer read-only commands until the user confirms a write action.
- If `xhs` is missing, login is invalid, or rate-control/auth errors occur, stop the workflow and report the recovery step from `$xhs-core-auth`.
- Do not hide reverse-engineered API risk. If a workflow may trigger platform risk controls, keep requests bounded and serial.

## Orchestration Pattern

1. Classify the user's goal and select the minimal child skill sequence.
2. Run `$xhs-core-auth` before the first authenticated command.
3. Pass concrete artifacts between stages: keyword, selected note ID or URL, xsec token, comment insights, title/body files, image paths, topics, and privacy mode.
4. For end-to-end workflows, summarize each stage as:
   - `auth`: ready or blocked,
   - `research`: strongest patterns and selected target,
   - `comments`: audience questions or pain points,
   - `draft`: title, body, topics, assets,
   - `publish`: dry-run result or final publish result.
5. Ask for explicit confirmation immediately before any write command.

## Default End-to-End Flow

```text
research topic -> select high-signal note -> analyze comments -> generate draft -> validate assets -> dry-run -> publish confirmation -> publish
```

Keep this skill concise. When implementation detail is needed, open the relevant child skill rather than expanding this file.
