# Alert Analysis & Correlation

[论文索引](README.md) · [返回主页](../README.md) · [来源清单](../resources/inventory.md)

告警调查、处置与跨源关联。每篇论文仅在主分类保存完整条目。

<!-- BEGIN GENERATED: category-index -->

- [From Investigation Failures to Reliable SOC Agents: Understanding and Improving LLM-Based Alert Triage](#aida) (2026) — 基于独立质疑与裁决的 SOC 告警调查。
- [SteinerLog: Prize Collecting the Audit Logs for Threat Hunting on Enterprise Network](#steinerlog) (2022) — 从已有告警关联跨主机攻击活动。

<!-- END GENERATED: category-index -->

<a id="aida"></a>

#### [From Investigation Failures to Reliable SOC Agents: Understanding and Improving LLM-Based Alert Triage](https://arxiv.org/abs/2610.10608) (2026)

Authors: Saimon Amanuel Tsegai; Alex Kantchelian; Danfeng (Daphne) Yao; Peng Gao

Venue: arXiv preprint

Keywords: 基于独立质疑与裁决的 SOC 告警调查

问题：

SOC 每天会收到大量安全告警。即使 LLM Agent 能调用 SIEM 查询日志，也可能因为检索结果不完整、错误理解上下文而把真实攻击告警误判为无害。

方法：

作者先构建 ALERT-BENCH，让 Agent 在实时 SIEM 环境中自行检索证据。随后提出 AIDA 多 Agent 框架：Strategist 提出带证据的判断，Adversary 从独立推理上下文挑战判断，Judge 根据双方意见和证据决定是否关闭告警或继续调查。调查过程保存在追加式 Investigation Ledger 中。

效果：

在 1,247 条告警上，原有五种调查策略的攻击告警漏报率至少为 40.4%；AIDA 的 F1 达到 0.958，漏报率降至 3.1%，另有 18.4% 的告警交由人工处理。在另一组 337 条告警的跨场景测试中，F1 为 0.927。arXiv+1

解决程度与局限：

这篇论文研究的是 Agent 如何调查告警，而不只是对日志做分类。它最值得借鉴的是“先收集证据—形成明确结论—独立质疑—裁决”的调查机制。不过，主要实验仍基于特定数据集中的攻击场景，不能直接等同于真实企业 SOC 的普遍表现，也没有证明大规模日志处理能力。

来源与核验：用户调研记录 L39。书目已核对；结果保留用户记录。[原始来源](https://arxiv.org/html/2610.10608v1)。

核验备注：作者姓名据 arXiv HTML v1 页首确认，避免沿用检索字段将 Danfeng 与 Yao 拆分的错误。

<a id="steinerlog"></a>

#### [SteinerLog: Prize Collecting the Audit Logs for Threat Hunting on Enterprise Network](https://doi.org/10.1145/3488932.3523261) (2022)

Authors: Not reported（作者名单待原文核验）

Venue: ACM Asia CCS 2022

Keywords: 从已有告警关联跨主机攻击活动

问题：

APT 活动通常由多个单独看起来并不危险的行为组成。单独分析每个告警可能无法判断它们是否属于同一攻击活动，而传统威胁狩猎需要分析人员手工关联不同主机的告警。

方法：

SteinerLog 接收已有情报驱动和异常检测系统产生的告警，利用因果分析找出可能属于攻击者活动的事件，再通过分层图遍历开展跨主机关联，识别受影响实体、重建攻击步骤，并生成攻击图。

效果：

论文报告系统能够实时检测 APT 活动，并可扩展到包含数百台工作站的企业系统。

解决程度与局限：

主要解决已有告警之间的关联和攻击活动重建问题，而不是从海量原始日志中独立发现所有异常。其输入依赖上游告警系统，因此上游检测质量会直接影响最终调查结果。

来源与核验：用户调研记录 L91。部分书目待核验；摘要保留用户记录。[原始来源](https://doi.org/10.1145/3488932.3523261)。

核验备注：出版方检索可识别题名与会议，但直接访问失败；作者与性能结论仍待全文核验。

<!-- BEGIN GENERATED: cross-references -->



<!-- END GENERATED: cross-references -->
