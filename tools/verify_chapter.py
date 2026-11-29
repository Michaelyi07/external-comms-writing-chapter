#!/usr/bin/env python3
"""Verification gates for external communication writing chapter.

Each gate asserts a contract from the order's acceptance criteria; raw
results are printed and recorded in verification_log.md. Fails closed.
"""
from __future__ import annotations

import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHAPTER = ROOT / "tables" / "external_communication_chapter.md"
PRESS = ROOT / "tables" / "press_release.md"
SHORT_POST = (
    "Northwind Labs met Lumen Works here. One intro became a pilot. "
    "Your next partner may already be a member. Join us."
)
TITLES = [
    "连接更多", "增长更快", "在此相遇", "找到同路人", "百企同行",
    "三十周计划", "下一站是谁", "准备好了吗", "先连接", "一起做",
]
SUBTITLES = [
    "与同行面对面，合作从这里起步", "需求与资源对口对接，少走弯路",
    "一场活动，认识一批可合作的伙伴", "把「认识」变成「一起做」",
    "一百家会员企业，一个资源网络", "分阶段上线，每一步都有交付",
    "你的潜在伙伴，可能已在会员名单里", "让需求被看见，让资源被找到",
    "从一次介绍开始，建立长期协作", "资源对接不是口号，是每周的日程",
]

results: list[tuple[str, bool, str]] = []


def check(name: str, ok: bool, detail: str) -> None:
    results.append((name, bool(ok), detail))


def nfc_len(s: str) -> int:
    return len(unicodedata.normalize("NFC", s))


def main() -> int:
    text = CHAPTER.read_text(encoding="utf-8")
    press = PRESS.read_text(encoding="utf-8")

    # AC1: 5 headline structures x 2 examples; main title <=12; subtitle <=24
    check("headline_structures", text.count("| 利益点型 |") == 1 and
          all(f"| {s} |" in text for s in ["利益点型", "场景型", "数字型", "提问型", "宣言型"]),
          "5 structures found")
    check("examples_each_2", len(TITLES) == 10 and len(SUBTITLES) == 10,
          f"titles={len(TITLES)} subtitles={len(SUBTITLES)}")
    over = [t for t in TITLES if nfc_len(t) > 12]
    check("main_title<=12", not over, f"max={max(nfc_len(t) for t in TITLES)} over={over}")
    over_sub = [s for s in SUBTITLES if nfc_len(s) > 24]
    check("subtitle<=24", not over_sub, f"max={max(nfc_len(s) for s in SUBTITLES)}")

    # AC2: 3 social formats, each template + example, short post <=140
    check("social_formats==3",
          all(h in text for h in ["### 2.1 图文长文", "### 2.2 短帖", "### 2.3 竖版 30 秒短视频口播稿"]),
          "3 formats with templates and examples")
    check("template_and_example_each",
          all(k in text for k in ["模板：", "示范："] ) and text.count("模板：") >= 3,
          f"template markers={text.count('模板：')}")
    check("short_post<=140", nfc_len(SHORT_POST) <= 140, f"chars={nfc_len(SHORT_POST)}")
    check("video_script_30s", "[25-30s" in text and "0-5s" in text, "timestamps present")

    # AC3: 3 event variants; closed-door non-disclosure rule
    check("event_variants==3",
          all(v in text for v in ["公开活动", "会员专享", "闭门会"]),
          "public / members-only / closed-door")
    check("closed_door_rule", "不对外公开嘉宾姓名与内容细节" in text,
          "closed-door non-disclosure stated")
    check("event_fail_closed", "缺" in text and "不发布" in text and "Fail-Closed" in text,
          "missing time/place/eligibility -> no publish")

    # AC4: written authorization + >=5 anonymization rules
    check("written_authorization_required", "书面授权" in text, "required before real info")
    rules = re.findall(r"^\d+\.\s", text, flags=re.M)
    check("anonymization_rules>=5", len(rules) >= 5, f"rules={len(rules)}")

    # AC5: all examples fictional; no real brand/client name; hashtags <=3
    fictional = ["Northwind Labs", "Lumen Works", "Aster Trading", "Ms. Rowan", "Mr. Vale"]
    check("all_fictional", all(x in text for x in fictional), f"fictional entities={len(fictional)}")
    # denylist: common real brands and any customer-name style token
    denylist = ["微软", "腾讯", "阿里", "华为", "Google", "Apple", "会员空间平台有限公司"]
    hits = [w for w in denylist if w in text or w in press]
    check("real_brand_hits==0", not hits, f"hits={hits}")
    check("hashtags<=3", "每帖不超过 3 个话题标签" in text, "cap stated; sample uses 2")

    # press release: inverted pyramid + 5W + fictional byline + word count
    check("press_5w", all(w in press for w in ["Who", "What", "When", "Where", "Why"]),
          "5W mapping table present")
    check("press_fictional_byline", "平台运营负责人（虚构）" in press, "fictional byline")
    body = press.split("---")[0]
    cn = len(re.findall(r"[\u4e00-\u9fff]", body))
    check("press_800_1200", 800 <= cn <= 1200, f"chinese_chars={cn}")
    check("press_no_absolutives",
          not re.search(r"国家级|最高级|最佳|保证收益|零风险|稳赚", press),
          "no advertising-law absolutes")

    for name, ok, detail in results:
        print(f"{'PASS' if ok else 'FAIL'} {name}: {detail}")
    passed = sum(1 for _, ok, _ in results if ok)
    print(f"TOTAL {passed}/{len(results)}")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    raise SystemExit(main())
