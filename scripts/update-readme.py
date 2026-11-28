#!/usr/bin/env python3
"""Render `xcpc training dashboard --window 30d --json` into README.md."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

START_MARKER = "<!-- XCPC-TRAINING-STATS:START -->"
END_MARKER = "<!-- XCPC-TRAINING-STATS:END -->"


def render_bar(ratio: float, width: int = 16) -> str:
    ratio = max(0.0, min(1.0, ratio))
    filled = round(ratio * width)
    return "█" * filled + "░" * (width - filled)


def build_markdown(data: dict) -> str:
    kpi = data.get("kpi") or {}
    buckets = [b for b in (data.get("difficulty_buckets") or []) if b.get("ac_count", 0) > 0]
    tags = (data.get("tag_distribution") or [])[:8]
    last_synced = data.get("last_synced_at") or "—"

    lines: list[str] = []
    lines.append(
        "| 累计 AC | 近 30 天 AC | 近 7 天 AC | 当前连击 | 最长连击 |"
    )
    lines.append("| :---: | :---: | :---: | :---: | :---: |")
    lines.append(
        f"| **{kpi.get('total_ac', 0):,}** "
        f"| **{kpi.get('month_ac', 0):,}** "
        f"| **{kpi.get('week_ac', 0):,}** "
        f"| **{kpi.get('streak_days', 0)}** 天 "
        f"| **{kpi.get('longest_streak_days', 0)}** 天 |"
    )

    if buckets:
        max_count = max(b["ac_count"] for b in buckets) or 1
        lines.append("")
        lines.append("### 难度分布（近 30 天统一 Rating）")
        lines.append("")
        lines.append("| 难度区间 | AC 数 | 占比分布 |")
        lines.append("| :--- | ---: | :--- |")
        for b in buckets:
            cnt = int(b["ac_count"])
            bar = render_bar(cnt / max_count)
            lines.append(f"| `{b['label']}` | {cnt:,} | `{bar}` |")

    if tags:
        lines.append("")
        lines.append("### 高频算法标签（Top 8）")
        lines.append("")
        lines.append("| 标签 | AC 数 | 平均 Rating |")
        lines.append("| :--- | ---: | ---: |")
        for t in tags:
            avg = t.get("avg_rating")
            avg_str = str(avg) if avg is not None else "—"
            lines.append(f"| `{t['tag']}` | {int(t['ac_count']):,} | {avg_str} |")

    lines.append("")
    lines.append(f"<sub>数据由 <code>xcpc sync</code> 与 <code>xcpc training dashboard --window 30d --json</code> 自动生成 · 最近同步：<code>{last_synced}</code></sub>")
    return "\n".join(lines)


def main() -> int:
    if len(sys.argv) != 3:
        print(f"usage: {sys.argv[0]} <dashboard.json> <README.md>", file=sys.stderr)
        return 2

    dashboard_path = Path(sys.argv[1])
    readme_path = Path(sys.argv[2])

    data = json.loads(dashboard_path.read_text(encoding="utf-8"))
    if not data.get("ok"):
        print("dashboard json does not have ok=true; skipping update", file=sys.stderr)
        return 1

    section = build_markdown(data)
    readme = readme_path.read_text(encoding="utf-8")

    pattern = re.compile(
        rf"{re.escape(START_MARKER)}.*?{re.escape(END_MARKER)}",
        re.DOTALL,
    )
    replacement = f"{START_MARKER}\n{section}\n{END_MARKER}"
    if not pattern.search(readme):
        print(f"markers not found in {readme_path}", file=sys.stderr)
        return 2

    updated = pattern.sub(replacement, readme, count=1)
    readme_path.write_text(updated, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
