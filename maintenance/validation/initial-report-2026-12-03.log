> Archived initial validation report. Commands and directory trees describe the pre-refactoring layout. Relative navigation links have been relocated.

# Validation report

检查日期：2026-12-03（Asia/Shanghai）。项目：[zer0ptr/awesome-llm-log-analysis](https://github.com/zer0ptr/awesome-llm-log-analysis)。

## Source coverage & content

| Check | Result |
|---|---|
| Total supplied records | 21 条调研记录 + 任务指定 CyberClear 1 条 |
| Total included papers | 22 篇独立论文 |
| Duplicate papers | 0；ID、标题、主 URL 唯一，完整条目只在主分类出现 |
| Missing records | 0；逐条与用户附件标题核对 |
| Preserved summaries | 原 21 条记录的 84 段摘要逐字段一致；只统一标题分隔符、字段名与列表格式 |
| CyberClear | 单独依据 arXiv:2609.32424v1 §3–5 / 附录 C 补充，不混入用户旧笔记 |
| Entry format | 22 个完整条目均含 Authors、Venue、Keywords 和四段中文说明 |
| Broken internal links | 0；路径、显式锚点与标题锚点检查通过 |
| External links | 46 个唯一 Markdown 外链；42 HTTP 成功、2 访问阻断、2 网络/证书未确认；当前清单 404/410 为 0 |
| Unverified metadata | 4 条仍有部分书目待核验，见下表 |
| Classification issues | 未发现重复主分类；安全与 Agent 为交叉索引，传统方法未强行标为 Agent |
| Citation | YAML 可解析，项目 URL 与必要字段已检查；未运行完整 CFF schema 校验 |
| Repository identity | 官方空仓库克隆到用户指定目录；origin 保持官方 URL |
| Publication | 未创建其他仓库，未提交 commit，未 push |

源覆盖检查直接读取用户提供的调研附件，比对 `source_heading` 与四个正文段落。论文说明中的数值仍属于用户文献笔记；除明确列出的书目核验和 CyberClear 原文阅读外，本次未逐表独立复核全部结果，也未重跑用户实验。

## Metadata requiring follow-up

| Record | Remaining issue |
|---|---|
| AMER-RCL | arXiv 书目已确认；ICSE-SEIP 2026 正式出版版本待确认 |
| LogRAG | 原记录没有 URL；当前 DOI 为题名匹配的候选入口，出版页需要 JavaScript 验证，作者与 venue 尚未完成原文核验；同名仓库的 ISSRE 标题不能直接替代当前条目 |
| LLM4Log | 保留原记录预印本标记；TOSEM 版本线索需直接核对出版记录 |
| SteinerLog | 题名/会议有出版方检索线索；直接请求 403，作者与全文细节待核验 |

年份与标题的其他差异均在[来源清单](../../resources/inventory.md)保留：RCACopilot、Logram、FlexLog、LogShrink 的预印本/在线/会议/卷期年区别；ANCHOR 方法名前缀与原文标题区别；出版方大小写差异。

## Link checks

完整机器报告：[link-check.json](initial-link-check.json)。检查时间使用该文件的 `checked_at_utc`，便于重新检查时追踪。

HTTP 成功只表示可取得响应，不能证明返回正文、书目完全匹配或全文开放。IEEE 页面在网页阅读工具中出现 JavaScript 验证，LogRAG 与 TRACE 的出版全文访问仍有限制；不能将 HTTP 200 等同于全文核验。

当前自动检查未确认项：

- [https://doi.org/10.1145/3488932.3523261](https://doi.org/10.1145/3488932.3523261) — blocked-or-error；403。
- [https://orbilu.uni.lu/bitstream/10993/68823/1/3597503.3608129.pdf](https://orbilu.uni.lu/bitstream/10993/68823/1/3597503.3608129.pdf) — unverified；<urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get local issuer certificate (_ssl.c:1000)>。
- [https://orbilu.uni.lu/handle/10993/66011](https://orbilu.uni.lu/handle/10993/66011) — unverified；<urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get local issuer certificate (_ssl.c:1000)>。
- [https://www.sciencedirect.com/science/article/pii/S0167404824006096](https://www.sciencedirect.com/science/article/pii/S0167404824006096) — blocked-or-error；403。

历史发现并处理：TRACE 作者 PDF 实时返回 404，现使用正式 DOI，旧地址以文字保留在论文备注中。两个 ORBilu 入口曾经可经网页检索读取，但本机 Python 请求无法验证证书链；未关闭 TLS 验证。未将 403、验证页或证书异常直接记为论文不存在。

视觉参考仓库的网页工具访问失败；初版按任务指定的简洁 Markdown、分类表和独立摘要页设计，未复制其内容。

## Experimental evidence

[实验文档](../../experiments/README.md)独立整理 ATLAS、NODLINK、CAPTAIN 和 CAPTAIN 无训练模式下的 MORSE 风格规则基线。粘贴中的重复表格已去重。缓存/原始输入、样本数、转换后事件数、训练轮数、分阶段耗时、峰值内存、预处理和模拟数据的限制均保留。

CAPTAIN 补充表个别总值与已舍入分项之和相差 0.01s，原总值未改写；ATLAS 8 轮墙钟总时长和单轮日志均值分别保留。模型效果、100 轮相对无训练是否更好、全量运行成本均未在当前实验中证实。

## Final local structure

```text
awesome-llm-log-analysis/
├── README.md
├── CONTRIBUTING.md
├── LICENSE
├── CITATION.cff
├── VALIDATION.md
├── .gitattributes
├── .gitignore
├── papers/
│   ├── general-log-analysis.md
│   ├── security-log-analysis.md
│   ├── apt-analysis.md
│   ├── log-analysis-agents.md
│   ├── alert-analysis.md
│   ├── system-debug-logs.md
│   ├── root-cause-analysis.md
│   └── log-processing-infrastructure.md
├── benchmarks/README.md
├── datasets/README.md
├── experiments/README.md
├── resources/
│   ├── README.md
│   ├── papers.json
│   ├── inventory.md
│   └── link-check.json
└── scripts/
    ├── maintain.py
    └── check_external_links.py
```

## Classification snapshot

- `alert-analysis`: 2
- `apt-analysis`: 7
- `general-log-analysis`: 2
- `log-processing-infrastructure`: 6
- `root-cause-analysis`: 2
- `system-debug-logs`: 3

安全日志与 Agent 两页各自作为次分类交叉索引，不增加总计。新增基础设施分类避免把非 LLM 解析/压缩/检索方法归成智能体。

## Recheck & remaining work

```console
python scripts/maintain.py --check
python scripts/check_external_links.py
```

本地结构与生成一致性检查已通过。后续补齐四条书目待核字段、外链受限目标的人工内容核验、用户实验原始日志/命令/硬件/输入哈希及准确性指标。维护者可选补充 CITATION.cff 的真实个人身份；当前仅采用项目级集合署名。发布需另获用户明确授权。
