# General Log Analysis

[论文索引](README.md) · [返回主页](../README.md) · [来源清单](../resources/inventory.md)

综述、通用日志理解与方法地图。每篇论文仅在主分类保存完整条目。

<!-- BEGIN GENERATED: category-index -->

- [SoK: LLM-based Log Parsing](#sok-log-parsing) (2025) — 29 种 LLM 日志解析方法的系统梳理。
- [LLM4Log: A Systematic Review of Large Language Model-based Log Analysis](#llm4log) (2026) — 覆盖日志分析全流程的 145 篇研究综述。

<!-- END GENERATED: category-index -->

<a id="sok-log-parsing"></a>

#### [SoK: LLM-based Log Parsing](https://arxiv.org/abs/2504.04877) (2025)

Authors: Viktor Beck; Max Landauer; Markus Wurzenberger; Florian Skopik; Andreas Rauber

Venue: arXiv preprint

Keywords: parsing, log data, large language models

问题：

系统日志通常是半结构化文本，不同程序、组件和版本生成的日志格式差异很大。传统解析器可能需要人工定义模板、正则表达式或其他配置；基于模型的解析方法又可能需要标注数据和微调，影响跨系统使用能力。

方法：

这篇 SoK 系统梳理了 29 种 LLM 日志解析方法，比较不同方法的提示学习、上下文学习、微调、人工配置和效率优化方式。作者还选择了七种开源 LLM 日志解析器，在公开数据集上进行基准测试，并分析复现情况。

效果：

研究指出，LLM 日志解析方法已经出现一些效率优化方向。例如，利用缓存复用已有日志模板，部分方法可以获得接近传统 Drain 解析器的运行效率。论文还强调，日志模板数量通常远小于日志行数量，且随着处理数据增多，新模板的出现速度会下降。

解决程度与局限：

这篇论文对我们非常重要，因为它能帮助我们理解如何在大规模日志中避免逐行调用 LLM。但日志解析只是预处理环节，解析得快并不意味着后续攻击调查也能达到相同规模。

来源与核验：用户调研记录 L26。书目已核对；结果保留用户记录。[原始来源](https://arxiv.org/abs/2504.04877)。

<a id="llm4log"></a>

#### [LLM4Log: A Systematic Review of Large Language Model-based Log Analysis](https://arxiv.org/abs/2604.16359) (2026)

Authors: Zeyang Ma; Jinqiu Yang; Tse-Hsun Chen

Venue: arXiv preprint（期刊版本待核验）

Keywords: Log analysis, Software logs, Large language models

问题：

传统日志分析研究往往将日志解析、异常检测、故障预测和根因分析分开研究，难以形成完整的分析流程。与此同时，LLM 方法虽然具备语义理解和跨来源信息整合能力，但也存在上下文长度、推理延迟、成本、数据隐私和幻觉问题。

方法：

作者系统整理了 LLM 在日志分析全流程中的研究，覆盖日志语句生成与维护、日志解析和结构化、异常检测、故障预测、根因分析和日志摘要等任务。论文根据检索与筛选流程整理了 145 篇研究，并总结 Prompt、ICL、RAG、微调、工具调用、Agent 和结果验证等技术路线。

效果：

该研究提供了一套覆盖多种日志分析任务的分类体系，并比较了不同方法的模型策略、数据集、指标和复现情况。其重要发现之一是：日志分布漂移、长尾事件和输出可信度仍然是实际部署的主要难题。

解决程度与局限：

这不是一个新算法，而是一篇非常适合建立完整文献地图的综述。建议优先阅读它的分类和参考文献，再按任务筛选真正适合复现的论文。注意它是综述，不代表其中 145 篇都采用 Agent，也不意味着所有工作都处理过 TB 级日志。

来源与核验：用户调研记录 L32。部分书目待核验；摘要保留用户记录。[原始来源](https://arxiv.org/abs/2604.16359)。

核验备注：检索到 TOSEM DOI 10.1145/3842759，出版页面不可访问；保留原预印本标记。

<!-- BEGIN GENERATED: cross-references -->



<!-- END GENERATED: cross-references -->
