# Benchmarks

[返回主页](../README.md)

本页列出日志分析与安全调查基准的任务、指标及评测边界。表中结果与数据规模均来自对应研究。

| Benchmark / study | Task & input | Evaluation | Paper / source | Availability & limits |
|---|---|---|---|---|
| CyberClear | 防守方日志到带证据的 APT provenance 图，不提供攻击线索 | DOT 相似度/编译成功率及五种语义评估 | [详细论文笔记](../papers/apt-analysis.md#cyberclear) · [项目页](https://cyberclear-bench.github.io/cyberclear/) | 450 个样本，318 单步、132 多步；难例仅 10 个。项目页称代码与完整基准待发表后公开，不能仅凭摘要视为全部已发布 |
| Alert-Bench / AIDA | 从告警开始，通过 live SIEM 主动检索周边证据 | F1、漏报率、人工升级比例 | [详细论文笔记](../papers/alert-analysis.md#aida) · [原论文](https://arxiv.org/abs/2610.10608) | 主实验 1,247 告警，跨场景 337 告警；跨 SOC 部署效果仍需验证 |
| SoK: LLM-based Log Parsing | 七种开源解析器的公开数据评测 | 解析效果、效率与复现性 | [详细笔记](../papers/general-log-analysis.md#sok-log-parsing) | 综述覆盖 29 种方法；不等于有 29 种都完成复现 |
| FlexLog / unstable logs | 不稳定日志下的异常检测 | F1、标签用量、训练/推理成本 | [详细笔记](../papers/system-debug-logs.md#flexlog) · [复现包](https://github.com/baharhadadi/LLM-meets-ML-Data-efficient-Anomaly-Detection-on-Unstable-Logs) | 需要微调；硬件与训练开销见笔记 |

推荐对新基准记录任务、采样单位、数据划分、标注来源、LLM judge 配置、重试预算、API 成本、吞吐量和验证边界。对于 CyberClear，应区分“图可编译”“步骤可执行”与“历史事件确实发生”。

实现的 CPU 运行开销见[实验测量](../experiments/README.md)。这些测量缺少准确率结果，不适用于跨方法检测效果排名。
