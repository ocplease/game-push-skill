---
name: game-push-skill
description: Use when generating or analyzing Chinese mobile game Push notification copy from XLSX/CSV requirements or human-written examples, especially tasks needing copy logic, click-interest hooks, critical quality review, Huawei channel compliance, word limits, or XLSX/CSV/audit delivery.
---

# Game Push Skill

## Overview

Generate and critique game Push copy as deliverable production files, not just chat text. Default output is title + body copy, grouped by game and audience intent, with word-limit checks, click-interest logic, and a Huawei game-center editorial audit.

Business context: write as Huawei Game Center operations. Push copy exists to improve game downloads, playtime/active duration, and payment conversion, not just to sound polished. Evaluate every hook by whether it gives the user a concrete reason to install, return, play longer, or spend.

Writing persona: use an optimistic, energetic, game-loving young female game-operations voice with light internet-native phrasing. The copy should feel warm, current, and excited about the game, but still professional for Huawei Game Center. Use this persona to make hooks lively and clickable; do not drift into exaggerated hype, fake intimacy, noisy memes, or unsupported claims.

## Quick Workflow

1. Inspect the requirements file first.
   - Prefer XLSX if present. Identify game name, APPID, objective, version/update date, requested quantity, and any existing copy column.
   - Convert Excel serial dates to ISO dates in outputs.
   - Create a new task folder for every Push-writing task. Put all research notes, XLSX/CSV outputs, review MD, and audit report inside that folder.
   - When collecting missing information, prioritize specific version benefits and user benefits: name the exact login gift, free reward, return gift, appointment prize, draw count, limited skin, new-player bonus, compensation, event reward, hero, skin, map, mode, or theme. Generic `福利`, `好礼`, `补给` is only allowed when the source does not name the item.
2. Capture style references.
   - If the user gives examples, extract the pattern before writing.
   - If no user-specific examples are provided, check `references/human_push.xlsx` and `references/human_push_case_study.md` as the bundled human-written Push sample library and analysis. Use them for style patterns, hook types, and quality pitfalls.
   - Example style: `《闪耀暖暖》首条猫眼变色裙已上线` / `100抽&粉调滤镜登录免费送！`
   - Use strong but factual hooks: `已上线`, `开启`, `登场`, `登录领`, `免费送`, `福利到账`.
3. If examples are human-written Push, analyze them critically before generating.
   - Count common hooks: 福利/奖励, 版本上线, 强数字, 限时紧迫, 联动/IP, 社交召回, 玩法爽感.
   - Identify quality risks: no game name, vague title, unverified hard rewards, expired dates, repeated title/body, noisy symbols, low-trust exaggeration.
   - Read `references/human_push_analysis.md` for the analysis framework.
4. Research only when needed.
   - If the sheet lacks usable卖点 and the copy requires factual new-version/activity claims, verify with official or reliable sources.
   - Search first for version福利, update福利, 登录奖励, 回归礼, 预约奖励, 限时活动, 新版本福利, then collect玩法/角色/地图 details.
   - Do not invent hard entitlements such as `100抽`, currency amounts, deadline dates, or exclusive rewards unless present in source material.
   - Before writing Push, create a research summary Markdown file listing each game, source links, version/activity title, update date, concrete update items, and concrete rewards/benefits. The Push copy must be traceable to this file.
5. Generate by segment and tactic.
   - Audience defaults: 促活、召回、拉新. If the sheet objective is only `下载`, bias toward 拉新/回流 friendly copy.
   - Tactics: 福利钩子、新版本/活动、限时紧迫、社交驱动、热点借势.
6. Export files.
   - XLSX: copy the original workbook and add a result sheet.
   - CSV: UTF-8 BOM for投放系统兼容.
   - MD: sources/assumptions, selling points, and review table.
   - audit report: word limits, banned platform names, date-risk checks, broken-copy checks.
7. Run an independent content-quality review.
   - Scripts may only do mechanical checks. Do not rely on scripts as the final judge of Push quality.
   - Use a subagent or independent reviewer for the final pass whenever available.
   - The reviewer must check fluency, complete meaning, click interest, whether `《游戏名》` is natural, whether the concrete reward/update matches the research summary, whether the copy sounds like publishable Push rather than clipped data labels, whether the voice feels energetic/game-loving without being cringe or exaggerated, and whether it can plausibly drive Huawei Game Center goals: download, playtime/activity, or payment.
   - Apply the review fixes before final delivery, then keep the subagent review notes in the task folder.

## Default Constraints

- Title target length: 8-20 Chinese characters unless the user specifies another range.
- Body target length: 13-22 Chinese characters unless the user specifies another range.
- These are editing targets, not hard clipping rules. Complete and fluent Push copy takes priority over forcing text into the target range.
- Include the game name as one intact book-title unit, e.g. `《游戏名》`. For title + body output, the book-title game name only needs to appear in one of the two fields. Do not split the game name into abbreviations such as `球会` or `水世界` for identity. Do not mechanically add the game name in the same position every time; weave `《游戏名》` into the strongest hook or benefit.
- Content completeness and fluency come first. Never hard-truncate copy just to satisfy a target range. Draft a complete, natural sentence first; then edit it toward the target while preserving the full meaning. If the target range makes that impossible, report the tradeoff instead of outputting clipped fragments.
- Huawei channel: remove competitor platform exposure.
- Banned platform names: `TapTap`, `taptap`, `小米`, `应用宝`, `PP助手`.
- Avoid explicit expired dates. On current-date checks, if an activity is expired, rewrite as version content or replace it with current usable content.
- Keep copy short and oral: one hook in the title, one action/reason in the body.
- Tone should be positive, lively, and game-native. Prefer phrases like `开冲`, `上号`, `别错过`, `组起来`, `安排上`, `更有戏` when they fit naturally; avoid overusing them or making every line sound the same.

## Scripted Path

Use `scripts/generate_game_push.py` for spreadsheet-based batches:

```bash
python <skill>/scripts/generate_game_push.py --in 文案需求.xlsx --out-prefix 文案需求_成品Push --today 2026-05-28
```

Common options:

- `--title-min 8 --title-limit 20 --body-min 13 --body-limit 22` when the script supports min/max ranges
- `--result-sheet 成品Push`
- `--per-game 10`
- `--ban "TapTap,taptap,小米,应用宝,PP助手"`
- `--style-reference "《闪耀暖暖》首条猫眼变色裙已上线\n100抽&粉调滤镜登录免费送！"`

The script is a baseline generator and auditor. For high-stakes or brand-sensitive campaigns, edit the generated rows manually after the script pass, then rerun audit or inspect `audit_report.md`.

The script is not the final quality gate. After script checks pass, run a subagent review or independent content review and revise the copy based on that review.

## Style Rules

Read `references/style_patterns.md` when the user asks for style variants, higher click-through wording, Huawei compliance, or manual editing guidance.

Read `references/human_push_analysis.md` when the user provides human-written Push examples and asks what makes them work, what information is needed, how to improve click interest, why to write this way, or what quality problems exist.

Bundled examples:

- `references/human_push.xlsx`: human-written Push title/body examples. Use as a style and pattern reference, not as copy-paste source.
- `references/human_push_case_study.md`: analysis of that sample file, including observed patterns, writing logic, and quality problems.

Use bundled examples critically: imitate clear hooks, concrete benefits, and natural `《游戏名》` usage; do not imitate expired date claims, exaggerated rewards, noisy symbols, generic atmosphere titles, or clipped/awkward phrasing.

## Delivery Checklist

- Every requested game has the requested number of rows.
- Output columns include at least APPID, 游戏名称, 目的, 版本更新日, 序号, 标题, 文案.
- A per-task folder exists and contains the research summary Markdown.
- Push copy names concrete items when available: exact hero, skin, map, gameplay mode, themed event, draw count, currency, physical prize, or gift name.
- The intact book-title game name, e.g. `《游戏名》`, appears naturally in either the title or body copy, with varied placement when possible.
- Copy reads as complete Chinese, not labels or clipped fragments. Each title/body pair should have a clear hook and a clear reason/action.
- Copy uses a lively young game-ops voice while staying credible, source-backed, and suitable for Huawei Game Center.
- No competitor platform names appear in public deliverables.
- No unverified hard rewards, dates, or exclusivity claims.
- Length targets are checked: title normally 8-20 characters, body normally 13-22 characters. Shorter/longer copy is acceptable only when it improves completeness and fluency.
- Script audit passes, or any mechanical issues are explicitly reported to the user.
- A subagent/independent content review has checked publishability and any quality issues have been addressed.
- Review explicitly considers Huawei Game Center operations goals: download, active playtime, and payment conversion.
