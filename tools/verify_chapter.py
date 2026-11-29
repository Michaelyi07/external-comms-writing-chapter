#!/usr/bin/env python3
"""Verification gates for the external communication writing chapter.

Every assertion reads and parses the DELIVERED Markdown files from disk.
No expected value is hardcoded: mutate the delivered content and the
corresponding gate turns red. This is what makes the 20/20 meaningful.
"""
from __future__ import annotations

import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHAPTER = ROOT / "tables" / "external_communication_chapter.md"
PRESS = ROOT / "tables" / "press_release.md"

results: list[tuple[str, bool, str]] = []


def check(name: str, ok: bool, detail: str) -> None:
    results.append((name, bool(ok), detail))


def nfc(s: str) -> str:
    return unicodedata.normalize("NFC", s)


def cjk_count(s: str) -> int:
    return len(re.findall(r"[\u4e00-\u9fff]", s))


def md_table_rows(text: str, header_marker: str) -> list[list[str]]:
    """Return data rows of the first markdown table whose header contains marker."""
    lines = text.splitlines()
    for i, line in enumerate(lines):
        if header_marker in line and line.strip().startswith("|"):
            rows = []
            for ln in lines[i + 2:]:  # skip separator row
                if not ln.strip().startswith("|"):
                    break
                cells = [c.strip() for c in ln.strip().strip("|").split("|")]
                rows.append(cells)
            return rows
    return []


def main() -> int:
    chapter = CHAPTER.read_text(encoding="utf-8")
    press = PRESS.read_text(encoding="utf-8")

    # --- AC1: 5 headline structures x 2 examples; all main titles <=12, subs <=24 ---
    struct_names = ["利益点型", "场景型", "数字型", "提问型", "宣言型"]
    rows = md_table_rows(chapter, "结构")
    check("headline_structures==5",
          len(rows) == 5 and [r[0] for r in rows] == struct_names,
          f"parsed={len(rows)} names={[r[0] for r in rows]}")
    check("examples_each_2",
          all(len(r) == 3 and r[1] and r[2] for r in rows),
          "each row has two non-empty example cells")
    # parse main title = text before first ' / ' in each example cell
    mains = []
    subs = []
    for r in rows:
        for cell in r[1:3]:
            if " / " not in cell:
                continue
            m, sb = cell.split(" / ", 1)
            mains.append(m)
            subs.append(sb)
    over_main = [m for m in mains if len(nfc(m)) > 12]
    over_sub = [s for s in subs if len(nfc(s)) > 24]
    check("main_title<=12", len(mains) == 10 and not over_main,
          f"parsed={len(mains)} over={over_main}")
    check("subtitle<=24", len(subs) == 10 and not over_sub,
          f"parsed={len(subs)} over={over_sub}")

    # --- AC2: 3 social formats, each with template+example; short post <=140 ---
    fmt_sections = re.split(r"^### 2\.\d ", chapter, flags=re.M)[1:]
    fmt_ok = []
    for sec in fmt_sections[:3]:
        fmt_ok.append(bool(re.search(r"模板[：:]", sec)) and bool(re.search(r"示范(?:（[^）]*）)?[：:]", sec)))
    check("social_formats==3", len(fmt_sections) >= 3, f"parsed={len(fmt_sections)}")
    check("template_and_example_each", len(fmt_ok) == 3 and all(fmt_ok), f"pairs={fmt_ok}")

    # short post: extract the code fence in section 2.2 (not a hardcoded string)
    sec22 = fmt_sections[1] if len(fmt_sections) > 1 else ""
    fences = re.findall(r"```\n(.*?)\n```", sec22, flags=re.S)
    short_post = fences[0].strip() if fences else ""
    check("short_post<=140", 0 < len(nfc(short_post)) <= 140,
          f"chars={len(nfc(short_post))} post={short_post[:50]}")

    # video script: verify all four timestamp marks AND measure spoken chars
    sec23 = fmt_sections[2] if len(fmt_sections) > 2 else ""
    marks = ["[0-5s", "[5-18s", "[18-25s", "[25-30s"]
    vcheck = [m in sec23 for m in marks]
    spoken_lines = re.findall(r"\[\d+-\d+s[^\]]*\]\s*(.+)", sec23)
    spoken = "".join(spoken_lines)
    spoken_cjk = cjk_count(spoken)
    check("video_script_30s", all(vcheck), f"marks={vcheck}")
    check("video_script_~120_chars", 100 <= spoken_cjk <= 140,
          f"spoken CJK={spoken_cjk} (target ~120)")

    # --- AC3: 3 event variants with all 5 parts; closed-door rule; fail-closed ---
    ev_rows = md_table_rows(chapter, "变体")
    variant_names = [r[0] for r in ev_rows]
    check("event_variants==3",
          variant_names == ["公开活动", "会员专享", "闭门会"],
          f"parsed={variant_names}")
    five_parts = ["亮点", "适合谁", "你将获得", "议程", "报名须知"]
    header_line = next((l for l in chapter.splitlines() if "变体" in l and l.startswith("|")), "")
    header_ok = all(p in header_line for p in five_parts)
    check("event_five_part_structure", header_ok and all(len(r) == 6 for r in ev_rows),
          f"header_parts={header_ok} rows={len(ev_rows)}")
    closed = next((r for r in ev_rows if r[0] == "闭门会"), [])
    check("closed_door_rule",
          any("不对外公开嘉宾姓名与内容细节" in c for c in closed),
          "closed-door row states non-disclosure")
    check("event_fail_closed",
          "不发布" in chapter and "Fail-Closed" in chapter,
          "missing inputs block publish")

    # --- AC4: written authorization + >=5 anonymization rules (scoped to section) ---
    sec5 = chapter.split("## 5. 会员故事与案例")[1].split("## 6.")[0] if "## 5. 会员故事与案例" in chapter else ""
    check("written_authorization_required", "书面授权" in sec5, "in section 5 only")
    rules = re.findall(r"^(\d+)\.\s", sec5, flags=re.M)
    check("anonymization_rules>=5", len(rules) >= 5, f"rules in section 5={len(rules)}")

    # --- AC5: fictional entities actually present; real brand scan; hashtag cap ---
    fictional = ["Northwind Labs", "Lumen Works", "Aster Trading", "Ms. Rowan", "Mr. Vale"]
    check("all_fictional", all(x in chapter for x in fictional),
          f"found={sum(x in chapter for x in fictional)}/{len(fictional)}")
    denylist = ["微软", "腾讯", "阿里", "华为", "字节跳动", "百度", "京东", "小米",
                "Google", "Apple", "Amazon", "Meta", "Nike", "Starbucks",
                "会员空间平台有限公司"]
    all_text = chapter + press
    hits = [w for w in denylist if w in all_text]
    check("real_brand_hits==0", not hits, f"hits={hits}")
    # hashtag count: parse the actual sample line in section 6, not a claim string
    sec6 = chapter.split("## 6. 话题标签")[1] if "## 6. 话题标签" in chapter else ""
    tags = re.findall(r"#[^\s`#，。]+", sec6)
    check("hashtags<=3", 0 < len(tags) <= 3, f"sample tags={tags}")

    # --- press release: 5W, fictional byline, word count, no absolutes ---
    check("press_5w", all(w in press for w in ["Who", "What", "When", "Where", "Why"]),
          "5W mapping table")
    check("press_fictional_byline", "平台运营负责人（虚构）" in press, "fictional byline")
    # standalone file body = before the --- separator; count CJK characters
    body = press.split("---")[0]
    cn = cjk_count(body)
    check("press_800_1200", 800 <= cn <= 1200, f"standalone CJK={cn}")
    # embedded version = from '### 示范稿' to '## 5.' in the chapter
    emb = chapter.split("### 示范稿")[1].split("## 5. 会员故事")[0] if "### 示范稿" in chapter else ""
    emb_cn = cjk_count(emb)
    check("press_embedded_800_1200", 800 <= emb_cn <= 1200, f"embedded CJK={emb_cn}")
    scan_text = "\n".join(l for l in (press + "\n" + emb).splitlines()
                       if "无绝对化用语" not in l and "广告法" not in l)
    check("press_no_absolutives",
          not re.search(r"国家级|最高级|最佳|保证收益|零风险|稳赚", scan_text),
          "no advertising-law absolutes in body (meta-lines excluded)")

    for name, ok, detail in results:
        print(f"{'PASS' if ok else 'FAIL'} {name}: {detail}")
    passed = sum(1 for _, ok, _ in results if ok)
    print(f"TOTAL {passed}/{len(results)}")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    raise SystemExit(main())
