# 对外传播写作章节（S4-BRAND-005）

语气指南第 4 章：海报标题、社交帖子、活动介绍、新闻稿与上线公告、会员故事与案例、话题标签。全部示范使用虚构企业与人物，无真实企业/人物/客户名称。

## 交付物

| 文件 | 内容 |
|---|---|
| `tables/external_communication_chapter.md` | 章节正文（Markdown，含嵌入新闻稿示范） |
| `word/external_communication_chapter.docx` | 同内容 Word 版（python-docx 原生重建，四门禁 PASS） |
| `tables/press_release.md` | 新闻稿示范原件与 5W 映射表 |
| `tables/press_release_count.txt` | 字数/计数实测记录 |
| `tools/verify_chapter.py` | 20 项自动闸（AC 逐条映射） |
| `verification_log.md` | 真实运行输出（20/20 PASS） |

## 运行验证

```bash
python tools/verify_chapter.py     # 20/20 PASS
```

内容门禁链（docx-formal-report 四命令）：`md_content_gate` → `build_docx_md` → `docx_precheck` → `docx_output_qa`，全部 PASS。

## 验收标准对照

1. 5 种标题结构 × 2 示范，主标题 ≤12 字（实测最长 5 字）、副标题 ≤24 字（最长 16 字）
2. 3 种社交体例各含模板+示范，短帖 114 字 ≤140
3. 活动介绍 3 变体（公开/会员专享/闭门会），闭门会写明不对外公开嘉宾与内容细节；缺时间/地点/资格 Fail-Closed
4. 会员故事：使用真实信息前须书面授权；7 条匿名化规则（≥5）
5. 全部示范虚构（Northwind Labs / Lumen Works / Aster Trading；Ms. Rowan / Mr. Vale），真实品牌与客户名扫描命中 0

前置知识正源：`知识卡-品牌文案与语气指南方法论_20261122`、`知识卡-广告法禁用词与文案合规词表_20261128`（均为同族订单萃取，知识不缺故未另派萃取专家）。
