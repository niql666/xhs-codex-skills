#!/usr/bin/env python3
"""Analyze Xiaohongshu comments with lightweight heuristics."""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
from collections import Counter


POSITIVE_TOKENS = {"好", "喜欢", "不错", "有用", "感谢", "赞", "收藏", "支持"}
NEGATIVE_TOKENS = {"差", "垃圾", "失望", "看不懂", "没用", "坑", "烦", "崩溃"}
STOPWORDS = {
    "这个",
    "那个",
    "真的",
    "就是",
    "感觉",
    "还是",
    "一下",
    "可以",
    "但是",
    "我们",
    "你们",
    "他们",
    "自己",
    "已经",
    "非常",
    "如果",
    "然后",
    "因为",
}


def run(cmd: list[str], timeout: int = 240) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        cmd,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=timeout,
        check=False,
    )


def extract_comments(payload: dict) -> list[str]:
    data = payload.get("data", payload)
    comments = data.get("comments", [])
    out: list[str] = []
    if not isinstance(comments, list):
        return out
    for item in comments:
        if not isinstance(item, dict):
            continue
        content = str(item.get("content") or "").strip()
        if content:
            out.append(content)
    return out


def sentiment_of(text: str) -> str:
    score = 0
    for token in POSITIVE_TOKENS:
        if token in text:
            score += 1
    for token in NEGATIVE_TOKENS:
        if token in text:
            score -= 1
    if score > 0:
        return "positive"
    if score < 0:
        return "negative"
    return "neutral"


def tokenize(text: str) -> list[str]:
    pieces = re.findall(r"[\u4e00-\u9fff]{2,}|[A-Za-z]{3,}", text.lower())
    return [p for p in pieces if p not in STOPWORDS]


def main() -> int:
    parser = argparse.ArgumentParser(description="Analyze XHS comments.")
    parser.add_argument("--target", required=True, help="Note URL, note id, or short index.")
    parser.add_argument("--xsec-token", default="", help="Optional xsec token.")
    parser.add_argument("--all", action="store_true", help="Fetch all pages of comments.")
    parser.add_argument("--max-comments", type=int, default=500, help="Maximum comments to analyze.")
    args = parser.parse_args()

    xhs = shutil.which("xhs")
    if not xhs:
        print(json.dumps({"ok": False, "code": "xhs_not_found", "message": "Install xiaohongshu-cli first."}, ensure_ascii=False, indent=2))
        return 127

    cmd = [xhs, "comments", args.target]
    if args.xsec_token:
        cmd.extend(["--xsec-token", args.xsec_token])
    if args.all:
        cmd.append("--all")
    cmd.append("--json")

    result = run(cmd)
    if result.returncode != 0:
        print(
            json.dumps(
                {"ok": False, "code": "xhs_command_failed", "message": result.stderr.strip() or result.stdout.strip()},
                ensure_ascii=False,
                indent=2,
            )
        )
        return 1

    payload = json.loads(result.stdout or "{}")
    comments = extract_comments(payload)[: max(1, args.max_comments)]
    total = len(comments)

    sentiment_counter: Counter[str] = Counter()
    keyword_counter: Counter[str] = Counter()
    question_count = 0
    for text in comments:
        sentiment_counter[sentiment_of(text)] += 1
        keyword_counter.update(tokenize(text))
        if "?" in text or "？" in text:
            question_count += 1

    reply_suggestions = [
        "Acknowledge user context first, then provide one concrete next step.",
        "Use short, direct replies for factual questions and point to specific details.",
        "For negative comments, confirm concern and offer a corrective action.",
    ]

    output = {
        "ok": True,
        "summary": {
            "total_comments": total,
            "question_count": question_count,
            "question_ratio": round(question_count / total, 4) if total else 0.0,
        },
        "sentiment": {
            "positive": sentiment_counter.get("positive", 0),
            "neutral": sentiment_counter.get("neutral", 0),
            "negative": sentiment_counter.get("negative", 0),
        },
        "keyword_top": keyword_counter.most_common(20),
        "reply_suggestions": reply_suggestions,
    }
    print(json.dumps(output, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
