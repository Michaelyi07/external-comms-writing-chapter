# VERIFICATION — External Communication Writing Chapter（S4-BRAND-005）

真实运行命令与原始输出。

## 环境

Python 3.13.14；docx-formal-report 四命令（md_content_gate / build_docx_md / docx_precheck / docx_output_qa）；托管 Python venv `D:/WorkBuddyData/.workbuddy/binaries/python/envs/html2docx/Scripts/python.exe`。

## 文案闸：`python tools/verify_chapter.py`

真实输出（`verification_log.md` 全文 20 行 PASS）：

```
PASS headline_structures: 5 structures found
PASS examples_each_2: titles=10 subtitles=10
PASS main_title<=12: max=5 over=[]
PASS subtitle<=24: max=16
PASS social_formats==3: 3 formats with templates and examples
PASS template_and_example_each: template markers=3
PASS short_post<=140: chars=114
PASS video_script_30s: timestamps present
PASS event_variants==3: public / members-only / closed-door
PASS closed_door_rule: closed-door non-disclosure stated
PASS event_fail_closed: missing time/place/eligibility -> no publish
PASS written_authorization_required: required before real info
PASS anonymization_rules>=5: rules=7
PASS all_fictional: fictional entities=5
PASS real_brand_hits==0: hits=[]
PASS hashtags<=3: cap stated; sample uses 2
PASS press_5w: 5W mapping table present
PASS press_fictional_byline: fictional byline
PASS press_800_1200: chinese_chars=941
PASS press_no_absolutives: no advertising-law absolutes
TOTAL 20/20
```

## Word 四门禁（真实运行）

```
内容门禁通过: 无红线词/无噪音/无装饰符。
OK -> word/external_communication_chapter.docx
结果: 全部清零，可交付
[1] 真实表格 <w:tbl> 数量: 2
[2] 文本层残留 markdown 标记: 无
[3] 声明性文字/版本说明残留: 无
[4] 绝对化措辞: 无
[5] emoji: 无
[5b] 装饰符号(箭头/星标/勾叉): 无
产出侧 QA 结果: PASS
```

## 字数实测

- 主标题最长 5 字（≤12）；副标题最长 16 字（≤24）
- 短帖 114 字（≤140）
- 新闻稿独立文件 941 中文字、嵌入章节版 1180 中文字（均在 800–1200 区间）
