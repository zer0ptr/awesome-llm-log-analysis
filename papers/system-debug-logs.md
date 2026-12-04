# System & DEBUG Log Analysis

[论文索引](README.md) · [返回主页](../README.md) · [来源清单](../resources/inventory.md)

系统日志异常检测；当前未单列 DEBUG 专项论文。每篇论文仅在主分类保存完整条目。

<!-- BEGIN GENERATED: category-index -->

- [LogRAG: Semi-Supervised Log-based Anomaly Detection with Retrieval-Augmented Generation](#lograg) (2024) — 半监督异常检测与检索增强复核。
- [LogGPT: Log Anomaly Detection via GPT](#loggpt) (2023) — 日志事件预测与强化学习微调。
- [LLM meets ML: Data-efficient Anomaly Detection on Unstable Logs](#flexlog) (2026) — 不稳定日志下的 LLM 与传统模型集成。

<!-- END GENERATED: category-index -->

<a id="lograg"></a>

#### [LogRAG: Semi-Supervised Log-based Anomaly Detection with Retrieval-Augmented Generation](https://doi.org/10.1109/ICWS62655.2024.00129) (2024)

Authors: Not reported（作者名单待原文核验）

Venue: Not reported（ICWS 2024 线索待原文核验）

Keywords: 半监督异常检测与检索增强复核

问题：

传统基于日志序列预测的异常检测方法，通常依赖日志解析器和稳定的事件序列。一旦解析出现错误，或者系统升级导致新的日志模板出现，检测器就可能产生较多误报。完全依赖训练数据也会限制模型对新日志的适应能力。

方法：

LogRAG 提出分阶段检测机制，分别使用 Log Tokens 和 Log Templates 两种信息进行分析，减少单一日志解析结果错误带来的影响。随后使用单类分类器描述正常行为，最后引入 RAG 和 LLM 对检测出的异常日志重新评估，通过检索相关历史信息辅助判断。

效果：

论文提出的机制主要针对日志解析错误、序列不稳定和新日志模板带来的误报问题，利用检索增强对异常检测结果进行二次判断。

解决程度与局限：

值得关注的地方是将传统轻量检测与 LLM 检查结合，而不是让 LLM 承担全部检测任务。不过它仍属于异常检测框架，不是完整的攻击调查 Agent；而且半监督分类器依然需要正常行为数据，不能据此认为完全不需要训练。

来源与核验：文献笔记 L14。部分书目待核验；实验结论尚待全文核对。[原始来源](https://ieeexplore.ieee.org/document/10707565/)。

核验备注：出版方页面有 JavaScript 验证，未完成书目核验。作者仓库标题为另一篇 ISSRE 投稿，不据此替换本记录。

<a id="loggpt"></a>

#### [LogGPT: Log Anomaly Detection via GPT](https://arxiv.org/abs/2309.14482) (2023)

Authors: Xiao Han; Shuhan Yuan; Mohamed Trabelsi

Venue: IEEE BigData 2023

Keywords: anomaly detection, log data, generative language model

问题：

传统日志异常检测经常把日志转换为事件序列，再使用 LSTM 或 Transformer 学习正常序列的模式。但常规语言模型的训练目标是预测下一个事件，这与最终的异常检测目标并不完全一致，因此预测能力好不一定意味着异常检测能力好。

方法：

LogGPT 使用 GPT 预测给定日志序列之后可能出现的日志事件，并进一步引入强化学习策略进行任务特定微调，使模型的训练目标更加贴近日志异常检测。其思路是将日志序列视为一种特殊语言，通过上下文学习正常系统行为，再识别偏离正常模式的事件。

效果：

作者在三个数据集上进行了实验，并报告 LogGPT 相比已有先进方法取得了明显提升。

解决程度与局限：

该方法展示了 GPT 类模型用于日志序列异常检测的可行性，但它仍然是需要训练和微调的模型。对 TB 级数据而言，序列切分、训练数据构造、推理吞吐量和长时间运行成本仍然需要单独评估。它也没有解决多实体攻击故事还原问题。

来源与核验：文献笔记 L19。书目已核对；实验结论见论文与研究笔记。[原始来源](https://ieeexplore.ieee.org/abstract/document/10386543)。

<a id="flexlog"></a>

#### [LLM meets ML: Data-efficient Anomaly Detection on Unstable Logs](https://orbilu.uni.lu/handle/10993/66011) (2026)

Authors: Fatemeh Hadadi; Qinghua Xu; Domenico Bianculli; Lionel Briand

Venue: ACM TOSEM 35(8), 2026

Keywords: 不稳定日志下的 LLM 与传统模型集成

问题：

传统日志异常检测通常假设日志格式和分布相对稳定，但软件升级、环境变化可能导致日志模板发生变化。模型在旧日志上训练后，遇到新格式时可能出现性能下降；与此同时，重新收集大量标注数据成本较高。

方法：

FlexLog 将微调后的 LLM 与决策树、KNN、前馈神经网络结合，通过集成投票完成异常判断。它使用 RAG 为 LLM 提供相关上下文，并通过缓存减少重复计算。作者还构造了四种不稳定日志数据集，以模拟训练和测试数据之间的分布差异。

效果：

相较于基线方法，FlexLog 至少提升 1.2 个百分点的 F1，同时减少超过 62.87 个百分点的标注数据使用量。单条日志序列的平均推理时间在 1 秒以内，但完整训练时间最高达到 23,706 秒（约 6 小时 35 分钟）。

解决程度与局限：

它解决的是日志分布变化和标注数据不足下的异常检测问题，并不是自主调查 Agent。需要特别注意：FlexLog 并非免训练方案，它对 LLM 使用 PEFT/LoRA 微调。实验环境为 28 核 CPU、2 张 NVIDIA L40S GPU 和 256GB 内存，因此不能据此认为它适合低配置设备。

来源与核验：文献笔记 L44。书目已核对；实验结论见论文与研究笔记。[原始来源](https://orbilu.uni.lu/handle/10993/66011)。

核验备注：作者仓库 BibTeX 为 2025 在线年；机构记录卷期年为 2026，条目采用卷期年，在线出版年份另列。

<!-- BEGIN GENERATED: cross-references -->



<!-- END GENERATED: cross-references -->
