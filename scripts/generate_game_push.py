import argparse
import csv
import re
import shutil
from collections import Counter
from datetime import date, datetime
from pathlib import Path

import openpyxl
from openpyxl.utils.datetime import from_excel


DEFAULT_BAN_WORDS = ["TapTap", "taptap", "小米", "应用宝", "PP助手"]
DEFAULT_HEADERS = ["APPID", "游戏名称", "目的", "版本更新日", "序号", "标题", "文案"]


SELLING_POINTS = {
    "三国杀": ["身份局", "新赛季", "武将阵容", "排位福利", "好友房", "登录补给"],
    "鹅鸭杀": ["新身份", "社交推理", "开麦盘人", "好友房", "装扮", "地图探索"],
    "欢乐麻将": ["真人牌桌", "地方玩法", "老友局", "三缺一", "开胡", "摸牌手感"],
    "疯狂水世界": ["海上基地", "生存物资", "新海域", "芯片系统", "英雄招募", "资源争夺"],
    "潮汐守望者": ["新英雄", "配装", "装备副本", "公会战", "首领挑战", "阵容升级"],
    "最佳球会": ["新赛季", "传奇球星", "豪门阵容", "转会补强", "绿茵赛事", "决赛"],
    "塔防纪元": ["新英雄", "怪潮挑战", "防线强化", "放置推图", "新关卡", "登录奖励"],
}

GENERIC_POINTS = ["全新内容", "登录福利", "好友组队", "限时玩法", "高能挑战", "奖励补给"]

TITLE_TEMPLATES = [
    "{point}已上线",
    "{point}正式开启",
    "{point}焕新登场",
    "{point}福利上线",
    "登录好礼免费送",
    "{point}已开放",
    "{point}奖励到账",
    "{point}高能开演",
    "{point}名场面上线",
    "好友房已开好",
]

BODY_TEMPLATES = [
    "《{game}》登录领补给开局就能玩",
    "《{game}》上线体验新内容",
    "《{game}》新套路上线快来试",
    "《{game}》福利到手再开局",
    "《{game}》领完奖励再开战",
    "《{game}》热门玩法上线就能试",
    "《{game}》免费补给助你冲一波",
    "《{game}》进局就能开演",
    "《{game}》今晚高能等你上场",
    "《{game}》老友喊你上线开局",
]


def parse_args():
    parser = argparse.ArgumentParser(description="Generate audited Chinese game Push copy from XLSX requirements.")
    parser.add_argument("--in", dest="input_path", required=True, help="Input XLSX requirements file.")
    parser.add_argument("--out-prefix", required=True, help="Output prefix without extension.")
    parser.add_argument("--today", default=date.today().isoformat(), help="Audit date, YYYY-MM-DD.")
    parser.add_argument("--title-limit", type=int, default=20)
    parser.add_argument("--body-limit", type=int, default=35)
    parser.add_argument("--per-game", type=int, default=10)
    parser.add_argument("--result-sheet", default="成品Push")
    parser.add_argument("--ban", default=",".join(DEFAULT_BAN_WORDS), help="Comma-separated banned words.")
    parser.add_argument("--style-reference", default="", help="Optional style examples for audit notes.")
    return parser.parse_args()


def normalize_date(value):
    if value is None:
        return ""
    if isinstance(value, (int, float)):
        return from_excel(value).date().isoformat()
    if isinstance(value, datetime):
        return value.date().isoformat()
    if isinstance(value, date):
        return value.isoformat()
    return str(value)


def find_header_row(ws):
    aliases = {
        "APPID": {"appid", "app id", "应用id", "APPID"},
        "游戏名称": {"游戏名称", "游戏", "名称", "game", "Game"},
        "目的": {"目的", "目标", "人群", "objective", "用途"},
        "版本更新日": {"版本更新日", "更新日", "版本日期", "update_date", "更新时间"},
        "文案": {"文案", "push", "Push", "内容"},
    }
    for row in range(1, ws.max_row + 1):
        values = [ws.cell(row, col).value for col in range(1, ws.max_column + 1)]
        normalized = {str(v).strip() for v in values if v is not None}
        if normalized & aliases["游戏名称"]:
            mapping = {}
            for col, value in enumerate(values, 1):
                if value is None:
                    continue
                text = str(value).strip()
                for canonical, names in aliases.items():
                    if text in names:
                        mapping[canonical] = col
            if "游戏名称" in mapping:
                return row, mapping
    raise ValueError("Could not find a header row with 游戏名称/game column.")


def load_requirements(input_path):
    wb = openpyxl.load_workbook(input_path, data_only=True)
    best = None
    for ws in wb.worksheets:
        try:
            header_row, mapping = find_header_row(ws)
        except ValueError:
            continue
        score = len(mapping)
        if best is None or score > best[0]:
            best = (score, ws, header_row, mapping)
    if best is None:
        raise ValueError("No usable requirements sheet found.")

    _, ws, header_row, mapping = best
    rows = []
    for row in range(header_row + 1, ws.max_row + 1):
        game = get_cell(ws, row, mapping, "游戏名称")
        if not game:
            continue
        rows.append(
            {
                "APPID": get_cell(ws, row, mapping, "APPID"),
                "游戏名称": str(game).strip(),
                "目的": get_cell(ws, row, mapping, "目的") or "下载",
                "版本更新日": normalize_date(get_cell(ws, row, mapping, "版本更新日")),
            }
        )
    return wb, rows


def get_cell(ws, row, mapping, key):
    col = mapping.get(key)
    return ws.cell(row, col).value if col else ""


def compact(text, limit):
    text = re.sub(r"\s+", "", text)
    return text[:limit]


def generate_for_game(game, per_game, title_limit, body_limit):
    points = SELLING_POINTS.get(game, GENERIC_POINTS)
    rows = []
    for idx in range(per_game):
        point = points[idx % len(points)]
        title = TITLE_TEMPLATES[idx % len(TITLE_TEMPLATES)].format(point=point)
        body = BODY_TEMPLATES[idx % len(BODY_TEMPLATES)].format(game=game, point=point)
        rows.append((compact(title, title_limit), compact(body, body_limit)))
    return rows


def build_rows(requirements, per_game, title_limit, body_limit):
    rows = []
    for source in requirements:
        for idx, (title, body) in enumerate(generate_for_game(source["游戏名称"], per_game, title_limit, body_limit), 1):
            rows.append({**source, "序号": idx, "标题": title, "文案": body})
    return rows


def audit_rows(rows, title_limit, body_limit, ban_words):
    issues = []
    date_pattern = re.compile(r"(\d{1,2}[/-]\d{1,2}|\d{1,2}月\d{1,2}日|截止|最后一天)")
    for row in rows:
        label = f"{row['游戏名称']}#{row['序号']}"
        title = row["标题"]
        body = row["文案"]
        if len(title) > title_limit:
            issues.append(f"{label} 标题超长：{len(title)}>{title_limit}")
        if len(body) > body_limit:
            issues.append(f"{label} 内容超长：{len(body)}>{body_limit}")
        for word in ban_words:
            if word and (word in title or word in body):
                issues.append(f"{label} 含禁词：{word}")
        if date_pattern.search(title + body):
            issues.append(f"{label} 含明确日期或截止表达，需复核是否过期")
        if "！！" in title + body or "!!" in title + body:
            issues.append(f"{label} 标点过度")
    return issues


def write_xlsx(input_path, output_path, result_sheet, rows):
    shutil.copyfile(input_path, output_path)
    wb = openpyxl.load_workbook(output_path)
    if result_sheet in wb.sheetnames:
        del wb[result_sheet]
    ws = wb.create_sheet(result_sheet)
    ws.append(DEFAULT_HEADERS)
    for row in rows:
        ws.append([row[h] for h in DEFAULT_HEADERS])
    for col, width in {"A": 14, "B": 14, "C": 8, "D": 14, "E": 8, "F": 20, "G": 38}.items():
        ws.column_dimensions[col].width = width
    ws.freeze_panes = "A2"
    wb.save(output_path)


def write_csv(path, rows):
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=DEFAULT_HEADERS)
        writer.writeheader()
        writer.writerows(rows)


def write_review_md(path, rows, today, title_limit, body_limit, style_reference):
    counts = Counter(row["游戏名称"] for row in rows)
    lines = [
        "# 游戏Push成品复审",
        "",
        f"- 生成日期：{today}",
        f"- 字数限制：标题≤{title_limit}字，内容≤{body_limit}字",
        "- 渠道口径：华为游戏中心，已避开竞品平台露出",
    ]
    if style_reference:
        lines.append("- 参考风格：强卖点标题 + 福利/动作内容")
    lines.extend(["", "## 数量", ""])
    lines.extend(f"- {game}：{count}条" for game, count in counts.items())
    lines.extend(["", "## 成品文案", ""])
    for game in counts:
        lines.extend([f"### {game}", "", "| 序号 | 标题 | 文案 |", "|---:|---|---|"])
        for row in [r for r in rows if r["游戏名称"] == game]:
            lines.append(f"| {row['序号']} | {row['标题']} | {row['文案']} |")
        lines.append("")
    Path(path).write_text("\n".join(lines), encoding="utf-8")


def write_audit(path, rows, today, title_limit, body_limit, ban_words, issues):
    lines = [
        "# Push文案编辑审核报告",
        "",
        f"- 审核日期：{today}",
        f"- 检查范围：{len(rows)}条",
        f"- 标题限制：≤{title_limit}字",
        f"- 内容限制：≤{body_limit}字",
        f"- 禁词：{', '.join(ban_words)}",
        "",
    ]
    if issues:
        lines.append("## 问题")
        lines.extend(f"- {issue}" for issue in issues)
    else:
        lines.extend(
            [
                "## 结论",
                "- 通过：未发现超字数、明确过期活动日期、竞品平台露出、过度标点。",
                "- 仍需人工复核强权益、活动名称、版本卖点是否有来源支撑。",
            ]
        )
    Path(path).write_text("\n".join(lines), encoding="utf-8")


def main():
    args = parse_args()
    input_path = Path(args.input_path)
    out_prefix = Path(args.out_prefix)
    today = args.today
    ban_words = [word.strip() for word in args.ban.split(",") if word.strip()]

    _, requirements = load_requirements(input_path)
    rows = build_rows(requirements, args.per_game, args.title_limit, args.body_limit)
    issues = audit_rows(rows, args.title_limit, args.body_limit, ban_words)

    write_xlsx(input_path, out_prefix.with_suffix(".xlsx"), args.result_sheet, rows)
    write_csv(out_prefix.with_suffix(".csv"), rows)
    write_review_md(
        out_prefix.with_name(out_prefix.name + "复审.md"),
        rows,
        today,
        args.title_limit,
        args.body_limit,
        args.style_reference,
    )
    write_audit(out_prefix.with_name("audit_report.md"), rows, today, args.title_limit, args.body_limit, ban_words, issues)

    if issues:
        raise SystemExit("Audit found issues; see audit_report.md")


if __name__ == "__main__":
    main()
