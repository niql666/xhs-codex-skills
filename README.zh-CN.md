# XHS Agent Skills

[English](README.md)

面向多 Agent 运行时的小红书技能簇，底层通过 [`xiaohongshu-cli`](https://github.com/jackwener/xiaohongshu-cli) 操作本地 `xhs` 命令。

这个仓库提供一个轻量入口技能和多个聚焦子技能，用于完成小红书调研、评论分析、图文笔记草稿生成、发布前校验和确认后发布。技能源码采用通用 `SKILL.md` 目录结构，可以安装到 Codex、Claude Code、OpenCLI/OpenClaw 风格运行时，以及其他支持本地技能或 Markdown 指令的 Agent。

## 这个技能簇能做什么

这个仓库让 Agent 学会通过本地 `xhs` CLI 执行小红书工作流：

- 在执行任何任务前检查 `xhs` 是否已安装、账号是否已登录。
- 调研小红书关键词、笔记、热门 feed、话题、用户和趋势信号。
- 分析评论里的用户问题、情绪倾向、高频关键词和回复角度。
- 将调研结果转成可发布的小红书图文笔记草稿。
- 发布前校验标题、正文、本地图片、话题和隐私模式。
- 对发布、评论、点赞、关注、删除等写操作强制要求用户明确确认。

这些技能本身不包含小红书 API 客户端。它们负责组织和约束 Agent 使用 [`xiaohongshu-cli`](https://github.com/jackwener/xiaohongshu-cli)，所以你需要单独安装该 CLI。

## 技能列表

- `xhs-suite`：技能簇入口，负责端到端工作流路由。
- `xhs-core-auth`：检查 `xhs` 可用性、登录状态和可恢复认证错误。
- `xhs-research`：通过 `xhs` 执行话题、笔记、feed、热榜、用户和趋势调研。
- `xhs-comment-intelligence`：抓取并总结笔记评论，提炼用户洞察。
- `xhs-publisher`：生成、校验、dry-run 并在明确确认后发布图文笔记。

## 典型工作流

端到端内容工作流：

```text
调研主题 -> 选择高信号笔记 -> 分析评论 -> 生成草稿 -> 校验素材 -> dry-run -> 发布确认 -> 发布
```

只读调研工作流：

```text
认证检查 -> 关键词/话题/热榜搜索 -> 总结内容模式 -> 生成选题角度
```

评论分析工作流：

```text
认证检查 -> 抓取笔记评论 -> 总结问题、情绪、关键词和回复建议
```

发布工作流：

```text
认证检查 -> 校验标题/正文/图片/话题 -> dry-run -> 展示最终 payload -> 等待明确确认 -> 发布
```

## 环境要求

- 支持本地技能或 Markdown 指令的 Agent 运行时。
- Python 3.10+。
- 已安装 `xiaohongshu-cli`，并且 `xhs` 在 `PATH` 中可用。
- 已通过 `xhs login` 登录小红书账号。

推荐使用 `uv` 安装 CLI：

```bash
uv tool install xiaohongshu-cli
```

如果没有 `uv`：

```bash
python3.12 -m venv .venv
.venv/bin/python -m pip install xiaohongshu-cli
```

验证 CLI：

```bash
xhs --help
xhs login
xhs status --json
```

## 安装技能

使用安装脚本安装到支持的平台：

```bash
./scripts/install.sh codex
./scripts/install.sh claude
./scripts/install.sh opencli
./scripts/install.sh openclaw
```

安装到自定义技能目录：

```bash
./scripts/install.sh generic /path/to/agent/skills
```

安装脚本会把所有 `skills/xhs-*` 目录复制到目标 Agent 的技能目录。

### 手动安装

复制 `skills/` 下的技能目录到 Codex 技能目录：

```bash
mkdir -p "$CODEX_HOME/skills"
cp -R skills/xhs-* "$CODEX_HOME/skills/"
```

如果没有设置 `CODEX_HOME`，Codex 通常使用：

```bash
mkdir -p "$HOME/.codex/skills"
cp -R skills/xhs-* "$HOME/.codex/skills/"
```

安装后重启或刷新 Agent，让它重新发现技能元数据。

对于其他 Agent，把 `skills/xhs-*` 复制到对应的本地技能目录即可。更多兼容说明见 [docs/compatibility.md](docs/compatibility.md)。

## 快速开始

安装技能并完成 `xhs` 登录后，可以直接让 Agent 使用入口技能：

```text
Use $xhs-suite to research "agent智能体应用", analyze comments from one high-signal note, draft a Xiaohongshu post, and prepare a publish confirmation payload.
```

Agent 预期行为：

1. 先运行认证守卫。
2. 通过 `xhs` 调研主题。
3. 如果有合适目标，选择一篇高信号笔记做评论分析。
4. 生成标题、正文、话题和图片素材建议。
5. 发布前先执行 dry-run。
6. 在任何真实写操作前请求用户明确确认。

## 使用示例

端到端协调：

```text
Use $xhs-suite to research "agent智能体应用", analyze comments, draft a post, and prepare publish confirmation.
```

只做调研：

```text
Use $xhs-research to scan hot career posts.
Use $xhs-research to search topics related to "AI自动化".
Use $xhs-research to find benchmark posts for "小红书运营".
```

分析评论：

```text
Use $xhs-comment-intelligence to analyze comments for this note URL.
Extract common questions and turn them into an FAQ outline.
```

准备发布：

```text
Use $xhs-publisher to dry-run this draft with these image paths.
Use $xhs-publisher to publish this note only after I confirm the final payload.
```

## 脚本命令示例

这些技能内置的脚本也可以由 Agent 或人类直接运行。

认证守卫：

```bash
python "$HOME/.codex/skills/xhs-core-auth/scripts/xhs_guard.py" --require-auth --json
```

关键词调研：

```bash
python "$HOME/.codex/skills/xhs-research/scripts/xhs_research.py" \
  --mode search \
  --keyword "AI自动化" \
  --limit 10
```

评论分析：

```bash
python "$HOME/.codex/skills/xhs-comment-intelligence/scripts/xhs_comment_intel.py" \
  --target "https://www.xiaohongshu.com/explore/xxxx" \
  --max-comments 100
```

发布 dry-run：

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

如果安装到 Claude Code、OpenCLI、OpenClaw 或自定义目录，请把 `$HOME/.codex/skills` 替换成 `scripts/install.sh` 使用的目标目录。

## 技能输出

- `xhs-core-auth`：返回 `xhs` 是否存在、账号是否已登录，以及阻塞时的恢复建议。
- `xhs-research`：返回 `xhs` search/feed/hot/topic/user 命令的 JSON，并要求 Agent 总结内容模式。
- `xhs-comment-intelligence`：返回评论总数、问题占比、情绪桶、高频关键词和回复建议。
- `xhs-publisher`：返回 dry-run payload 或发布结果，包括标题、正文、图片路径、话题、隐私模式和最终 `xhs post` 命令形态。

## 发布契约

发布属于第三方代表性操作，所以 `xhs-publisher` 必须遵守以下契约：

- 没有至少一张有效本地图片时，不允许发布。
- 没有用户即时明确确认时，不允许发布。
- 发布前必须展示最终标题、正文、图片路径、话题和隐私模式。
- 优先先执行 `--dry-run`。
- 遇到认证失败或平台风控时停止并报告，不做激进重试。

确认语示例：

```text
Confirm publish this public note.
Confirm publish this private note.
```

## 安全说明

- 底层 CLI 使用逆向的小红书 API 行为，请负责使用，并预期可能触发平台风控。
- 发布技能在发帖前必须获得用户即时确认。
- 不要请求、提交或记录原始 cookie、session token 或私密账号数据。
- 保持请求有界、串行，降低触发风控的风险。
- 遵守小红书条款、本地法律和创作者/社区规范。

## 仓库结构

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

每个技能包含自己的 `SKILL.md`、可选的 `agents/openai.yaml`，以及支撑脚本或参考文档。

## 许可证

MIT。见 [LICENSE](LICENSE)。
