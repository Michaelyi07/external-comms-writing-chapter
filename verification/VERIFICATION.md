# VERIFICATION — External Communication Writing Chapter（S4-BRAND-005）

真实运行命令与原始输出。

## 环境

Windows 11 x64；Python 3.13.14；docx-formal-report 四命令（md_content_gate / build_docx_md / docx_precheck / docx_output_qa），托管 venv `D:/WorkBuddyData/.workbuddy/binaries/python/envs/html2docx/Scripts/python.exe`。

## 文案闸：`python tools/verify_chapter.py`

脚本从交付 Markdown **实际解析**每一项（表格行、code fence、时间段台词、章节内嵌新闻稿），不硬编码期望值。原始输出全文（`verification_log.md`）：

```
PASS headline_structures==5: parsed=5 names=['利益点型', '场景型', '数字型', '提问型', '宣言型']
PASS examples_each_2: each row has two non-empty example cells
PASS main_title<=12: parsed=10 over=[]
PASS subtitle<=24: parsed=10 over=[]
PASS social_formats==3: parsed=3
PASS template_and_example_each: pairs=[True, True, True]
PASS short_post<=140: chars=114 post=Northwind Labs met Lumen Works here. One intro bec
PASS video_script_30s: marks=[True, True, True, True]
PASS video_script_~120_chars: spoken CJK=119 (target ~120)
PASS event_variants==3: parsed=['公开活动', '会员专享', '闭门会']
PASS event_five_part_structure: header_parts=True rows=3
PASS closed_door_rule: closed-door row states non-disclosure
PASS event_fail_closed: missing inputs block publish
PASS written_authorization_required: in section 5 only
PASS anonymization_rules>=5: rules in section 5=7
PASS all_fictional: found=5/5
PASS real_brand_hits==0: hits=[]
PASS hashtags<=3: sample tags=['#资源对接', '#会员活动']
PASS press_5w: 5W mapping table
PASS press_fictional_byline: fictional byline
PASS press_800_1200: standalone CJK=939
PASS press_embedded_800_1200: embedded CJK=1172
PASS press_no_absolutives: no advertising-law absolutes in body (meta-lines excluded)
TOTAL 23/23
```

### 变异实测（证明非循环验证）

临时把表格中一条主标题改为 30+ 字 → `FAIL main_title<=12: parsed=10 over=['连接更多但是这句话被故意加长到远远超过十二个字的限制']`，TOTAL 22/23；还原后 TOTAL 23/23。证明断言真实读交付内容、删改即红。

## Word 四门禁（真实运行）

```
内容门禁通过: 无红线词/无噪音/无装饰符。
OK -> word/external_communication_chapter.docx
结果: 全部清零，可交付
[1] 真实表格 <w:tbl> 数量: 3
[2] 文本层残留 markdown 标记: 无
[3] 声明性文字/版本说明残留: 无
[4] 绝对化措辞: 无
[5] emoji: 无
[5b] 装饰符号(箭头/星标/勾叉): 无
产出侧 QA 结果: PASS
```

Word 内容层独立复核：3 个真实表格、77 段落、反引号/markdown 残留段落 0；关键内容（利益点型/闭门会/书面授权/匿名化/5W/模板）全部 present。

## 计数口径

- 主标题 3–5 NFC 字（≤12）；副标题脚本逐条解析（≤24）
- 短帖 114 NFC 字（从章节 code fence 解析，≤140）
- 口播台词约 120 中文字（4 个时间段台词实测）
- 新闻稿独立文件 939 中文字；章节嵌入版 1172 中文字（两者均在 800–1200 区间）

## 机械预检

`tools/preflight.py --dir deliverables/2674_comm_chapter` → 6 闸全 PASS（脱敏/禁词/数字一致性/点名文件/截图有效性/仓库状态）。
