# jiangly-profile

[![Update Profile](https://github.com/lihaoze123/jiangly-profile/actions/workflows/update-profile.yml/badge.svg)](https://github.com/lihaoze123/jiangly-profile/actions/workflows/update-profile.yml)
[![Codeforces](assets/cf-badge-flat.svg)](https://codeforces.com/profile/jiangly)
[![AtCoder](assets/atcoder-badge-flat.svg)](https://atcoder.jp/users/jiangly)

基于 [XCPC Workstation](https://github.com/lihaoze123/xcpc-workstation) CLI 与官方社区插件 [`profile-card`](https://github.com/lihaoze123/xcpc-plugin-profile-card) 构建的自动化个人主页示例仓库。通过 GitHub Actions 每天定时无头生成 **段位色 Rating 徽章**、**高清矢量社交名片** 与 **跨平台训练统计摘要**，无需浏览器或第三方渲染服务。

## Rating 徽章（`for-the-badge`）

<p align="center">
  <a href="https://codeforces.com/profile/jiangly"><img src="assets/cf-badge.svg" alt="Codeforces Rating Badge" /></a>
  &nbsp;
  <a href="https://atcoder.jp/users/jiangly"><img src="assets/atcoder-badge.svg" alt="AtCoder Rating Badge" /></a>
</p>

## 选手社交名片（`profile-card:render_card`）

<p align="center">
  <a href="https://codeforces.com/profile/jiangly"><img src="assets/cf-card.svg" width="340" alt="Codeforces Profile Card" /></a>
  &nbsp;&nbsp;
  <a href="https://atcoder.jp/users/jiangly"><img src="assets/atcoder-card.svg" width="340" alt="AtCoder Profile Card" /></a>
</p>

## 跨平台训练统计（`xcpc sync` + `xcpc training dashboard`）

<!-- XCPC-TRAINING-STATS:START -->
| 累计 AC | 近 30 天 AC | 近 7 天 AC | 当前连击 | 最长连击 |
| :---: | :---: | :---: | :---: | :---: |
| **10,497** | **31** | **0** | **0** 天 | **24** 天 |

### 难度分布（近 30 天统一 Rating）

| 难度区间 | AC 数 | 占比分布 |
| :--- | ---: | :--- |
| `<1200` | 1 | `██░░░░░░░░░░░░░░` |
| `1600-1999` | 1 | `██░░░░░░░░░░░░░░` |
| `2000-2399` | 5 | `█████████░░░░░░░` |
| `2400-2799` | 1 | `██░░░░░░░░░░░░░░` |
| `2800+` | 9 | `████████████████` |

### 高频算法标签（Top 8）

| 标签 | AC 数 | 平均 Rating |
| :--- | ---: | ---: |
| `dp` | 7 | 2833 |
| `greedy` | 5 | 2667 |
| `combinatorics` | 4 | 3200 |
| `math` | 4 | 3100 |
| `binary search` | 3 | 2700 |
| `bitmasks` | 3 | 3350 |
| `games` | 3 | 2700 |
| `implementation` | 3 | 3233 |

<sub>数据由 <code>xcpc sync</code> 与 <code>xcpc training dashboard --window 30d --json</code> 自动生成 · 最近同步：<code>2026-12-02T19:35:31Z</code></sub>
<!-- XCPC-TRAINING-STATS:END -->

## 工作流与本地复现

仓库的自动化逻辑全部位于 [`.github/workflows/update-profile.yml`](.github/workflows/update-profile.yml)，核心只依赖单个 `xcpc` 二进制：

```bash
# 1. 安装并信任 profile-card 插件
xcpc plugin install profile-card
xcpc plugin trust profile-card
xcpc plugin enable profile-card

# 2. 无头生成 Rating 徽章与社交名片 SVG
xcpc tool run profile-card:render_badge --input platform=codeforces --input handle=jiangly --input style=for-the-badge --json \
  | jq -r '.blocks[] | select(.type=="svg") | .svg' > assets/cf-badge.svg

xcpc tool run profile-card:render_card --input platform=codeforces --input handle=jiangly --json \
  | jq -r '.blocks[] | select(.type=="svg") | .svg' > assets/cf-card.svg

# 3. 同步多平台 OJ 提交并输出训练看板 JSON
xcpc sync handle codeforces jiangly
xcpc sync handle atcoder jiangly
xcpc sync
xcpc training dashboard --window 30d --json > dashboard.json
python3 scripts/update-readme.py dashboard.json README.md
```

## 致谢与声明

- 展示数据全部来自 [jiangly](https://codeforces.com/profile/jiangly) 在 Codeforces 与 AtCoder 的公开 API 信息。
- 本仓库仅作为 [XCPC Workstation](https://github.com/lihaoze123/xcpc-workstation) 插件生态与无头 CLI 工作流的演示示例。
