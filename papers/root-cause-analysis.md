# Root Cause Analysis

[论文索引](README.md) · [返回主页](../README.md) · [来源清单](../resources/inventory.md)

云故障与微服务根因定位。每篇论文仅在主分类保存完整条目。

<!-- BEGIN GENERATED: category-index -->

- [Automatic Root Cause Analysis via Large Language Models for Cloud Incidents](#rcacopilot) (2024) — 云故障诊断工作流与根因分类。
- [Agentic Memory Enhanced Recursive Reasoning for Root Cause Localization in Microservices](#amer-rcl) (2026) — 递归多模态推理与跨告警记忆。

<!-- END GENERATED: category-index -->

<a id="rcacopilot"></a>

#### [Automatic Root Cause Analysis via Large Language Models for Cloud Incidents](https://arxiv.org/abs/2305.15778) (2024)

Authors: Yinfang Chen; Huaibing Xie; Minghua Ma; Yu Kang; Xin Gao; Liu Shi; Yunjie Cao; Xuedong Gao; Hao Fan; Ming Wen; Jun Zeng; Supriyo Ghosh; Xuchao Zhang; Chaoyun Zhang; Qingwei Lin; Saravan Rajmohan; Dongmei Zhang; Tianyin Xu

Venue: EuroSys 2024

Keywords: Root Cause Analysis, Large Language Models, Cloud Systems

问题：

云平台发生故障时，工程师需要同时检查日志、指标、调用链和历史故障记录。传统人工排查需要大量时间，而且信息可能过多、过少，或者存在噪声。单纯微调模型也存在训练成本高、数据需求大以及难以持续适应新故障类型的问题。

方法：

提出 RCACopilot，将故障调查流程组织成可配置的 Incident Handler。不同 Handler 根据告警类型自动执行诊断信息收集，再将收集到的多源信息交给 LLM，预测根因类别并生成解释。重点不是让 LLM 直接读取全部系统日志，而是先通过预定义工作流收集与当前事件有关的信息。

效果：

使用微软一年的真实故障数据进行评估，根因分析准确率最高达到 0.766。诊断信息收集组件已经在微软实际使用超过四年，根因预测组件也进行了实际部署测试。

解决程度与局限：

它证明了 LLM 可以嵌入真实云故障调查流程，并且能通过工作流减少无关信息。但它依赖针对告警类型设计的 Handler，并非完全自主的通用日志调查 Agent。

来源与核验：文献笔记 L2。书目已核对；实验结论见论文与研究笔记。[原始来源](https://yinfangchen.github.io/assets/pdf/rcacopilot_paper.pdf)。

核验备注：条目年份对应会议年；arXiv 首发于 2023。

<a id="amer-rcl"></a>

#### [Agentic Memory Enhanced Recursive Reasoning for Root Cause Localization in Microservices](https://arxiv.org/abs/2601.02732) (2026)

Authors: Lingzhe Zhang; Tong Jia; Yunpeng Zhai; Leyi Pan; Chiming Duan; Minghua He; Mengxi Jia; Ying Li

Venue: arXiv preprint（会议版本待核验）

Keywords: Root Cause Localization, Agentic Memory, Recursion Reasoning

问题：

现有 LLM 故障诊断方法通常独立分析每个告警，容易产生浅层推理，而且相邻告警之间可能存在大量重复信息，导致重复调用模型、推理延迟较高。另一方面，真正的故障根因可能隐藏在多个服务、调用链和日志之间。

方法：

提出 AMER-RCL，使用 MetaAgent 协调 Trace Agent、Log Agent、Metric Agent 和 Consolidator。通过递归推理逐步检查候选根因，并使用 Agentic Memory 保存历史告警的因果图和推理过程，遇到相似告警时复用已有分析。Log Agent 根据时间窗口、目标组件和日志相关性筛选日志，而不是直接处理全部日志。

效果：

在 AIOps 2022、TrainTicket 和 FAMOS-Mall 三个数据集上测试。论文报告其根因定位表现超过对比方法，平均相对第二优方法提升约 15.75%；批量告警分析中，相比已有 LLM 方法获得超过 3.5 倍加速。

解决程度与局限：

该 Agent 架构实现了同时处理日志筛选、跨模态关联和重复分析问题。但它依赖微服务调用链、指标和结构化因果图，不能直接等同于面向任意格式 APT 审计日志的方案。

来源与核验：文献笔记 L8。部分书目待核验；实验结论尚待全文核对。[原始来源](https://arxiv.org/abs/2601.02732)。

核验备注：检索到 ICSE-SEIP 2026 线索，尚未用出版方页面确认；保守引用预印本。

<!-- BEGIN GENERATED: cross-references -->



<!-- END GENERATED: cross-references -->
