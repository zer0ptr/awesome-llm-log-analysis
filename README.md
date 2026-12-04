# Awesome LLM for Log Analysis

A curated collection of research papers, benchmarks, datasets, and tools on LLM-based log analysis, intelligent log understanding, and agentic log analytics.

[Official repository](https://github.com/zer0ptr/awesome-llm-log-analysis) · [CC BY 4.0](LICENSE)

## Contents

- [Overview](#overview)
- [Research Categories](#research-categories)
- [Papers](#papers)
- [Benchmarks](#benchmarks)
- [Datasets](#datasets)
- [Tools](#tools)
- [Experiments](#experiments)
- [Contributing](#contributing)
- [Citation](#citation)

## Overview

The collection covers security and non-security log analysis: parsing, anomaly detection, alert correlation, APT investigation, provenance analysis, system diagnosis, and root cause analysis. Traditional parsing, compression, and search methods provide context for research on LLMs and agents.

## Research Categories

<!-- BEGIN GENERATED: categories -->

**22 papers**, counted once by primary category.

| Category | Papers |
|---|---:|
| [General Log Analysis](papers/general-log-analysis.md) | 2 |
| [Security Log Analysis](papers/security-log-analysis.md) | 0 (cross-references) |
| [APT Analysis & Attack Provenance](papers/apt-analysis.md) | 7 |
| [Log Analysis Agents](papers/log-analysis-agents.md) | 0 (cross-references) |
| [Alert Analysis & Correlation](papers/alert-analysis.md) | 2 |
| [System & DEBUG Log Analysis](papers/system-debug-logs.md) | 3 |
| [Root Cause Analysis](papers/root-cause-analysis.md) | 2 |
| [Log Processing Infrastructure](papers/log-processing-infrastructure.md) | 6 |

<!-- END GENERATED: categories -->

## Papers

Detailed entries discuss each paper's problem, method, results, and limitations. See the [paper collection](papers/README.md) and [bibliographic inventory](resources/inventory.md) for source and publication notes.

<!-- BEGIN GENERATED: paper-index -->

### General Log Analysis

- [SoK: LLM-based Log Parsing](papers/general-log-analysis.md#sok-log-parsing) (2025) — 29 种 LLM 日志解析方法的系统梳理。
- [LLM4Log: A Systematic Review of Large Language Model-based Log Analysis](papers/general-log-analysis.md#llm4log) (2026) — 覆盖日志分析全流程的 145 篇研究综述。

### APT Analysis & Attack Provenance

- [SLEUTH: Real-time Attack Scenario Reconstruction from COTS Audit Data](papers/apt-analysis.md#sleuth) (2017) — 审计依赖图与标签传播攻击场景重建。
- [TRACE: Enterprise-Wide Provenance Tracking for Real-Time APT Detection](papers/apt-analysis.md#trace) (2021) — 跨主机企业级因果证据跟踪。
- [MotifTrace: Multi-stage Attack Investigation via Automated Stage Discovery and Path Reconstruction on Provenance Graphs](papers/apt-analysis.md#motiftrace) (2026) — 自动阶段发现与攻击路径重建。
- [OCR-APT: Reconstructing APT Stories from Audit Logs using Subgraph Anomaly Detection and LLMs](papers/apt-analysis.md#ocr-apt) (2025) — 异常子图检测与 LLM 攻击故事重建。
- [Know the Normal, Track the Attack: Context-Grounded and Stateful LLM Investigation over System Provenance](papers/apt-analysis.md#anchor) (2026) — 带环境基线与跨窗口状态的 LLM 调查。
- [A Multi-source Log Semantic Analysis-based Attack Investigation Approach](papers/apt-analysis.md#multi-source) (2025) — 应用日志与系统日志的语义融合调查。
- [CyberClear: A Benchmark for LLM Agent Systems on APT Attack Chain Provenance](papers/apt-analysis.md#cyberclear) (2026) — 长上下文 APT 攻击链溯源基准与 CyberProvenance。

### Alert Analysis & Correlation

- [From Investigation Failures to Reliable SOC Agents: Understanding and Improving LLM-Based Alert Triage](papers/alert-analysis.md#aida) (2026) — 基于独立质疑与裁决的 SOC 告警调查。
- [SteinerLog: Prize Collecting the Audit Logs for Threat Hunting on Enterprise Network](papers/alert-analysis.md#steinerlog) (2022) — 从已有告警关联跨主机攻击活动。

### System & DEBUG Log Analysis

- [LogRAG: Semi-Supervised Log-based Anomaly Detection with Retrieval-Augmented Generation](papers/system-debug-logs.md#lograg) (2024) — 半监督异常检测与检索增强复核。
- [LogGPT: Log Anomaly Detection via GPT](papers/system-debug-logs.md#loggpt) (2023) — 日志事件预测与强化学习微调。
- [LLM meets ML: Data-efficient Anomaly Detection on Unstable Logs](papers/system-debug-logs.md#flexlog) (2026) — 不稳定日志下的 LLM 与传统模型集成。

### Root Cause Analysis

- [Automatic Root Cause Analysis via Large Language Models for Cloud Incidents](papers/root-cause-analysis.md#rcacopilot) (2024) — 云故障诊断工作流与根因分类。
- [Agentic Memory Enhanced Recursive Reasoning for Root Cause Localization in Microservices](papers/root-cause-analysis.md#amer-rcl) (2026) — 递归多模态推理与跨告警记忆。

### Log Processing Infrastructure

- [Logram: Efficient Log Parsing Using n-Gram Dictionaries](papers/log-processing-infrastructure.md#logram) (2020) — n-gram 字典解析与 Spark 扩展。
- [Drain: An Online Log Parsing Approach with Fixed Depth Tree](papers/log-processing-infrastructure.md#drain) (2017) — 固定深度树的在线日志解析。
- [LogCrisp: Fast Aggregated Analysis on Large-scale Compressed Logs by Enabling Two-Phase Pattern Extraction and Vectorized Queries](papers/log-processing-infrastructure.md#logcrisp) (2025) — 近 7TB 压缩日志上的聚合查询。
- [LogCloud: Fast Search of Compressed Logs on Object Storage](papers/log-processing-infrastructure.md#logcloud) (2025) — 对象存储上压缩日志的全文检索。
- [On the Feasibility of Parser-based Log Compression in Large-Scale Cloud Systems](papers/log-processing-infrastructure.md#logreducer) (2021) — 面向数值变量的日志压缩。
- [LogShrink: Effective Log Compression by Leveraging Commonality and Variability of Log Data](papers/log-processing-infrastructure.md#logshrink) (2024) — 利用日志共性与变化性的压缩机制。

<!-- END GENERATED: paper-index -->

## Benchmarks

[Benchmark index](benchmarks/README.md): CyberClear, Alert-Bench, and evaluations of log parsing and unstable-log anomaly detection.

## Datasets

[Dataset index](datasets/README.md): system logs, microservice telemetry, and security audit datasets, with source and availability notes.

## Tools

[Tools index](tools/README.md): open-source implementations, research artifacts, and project resources.

## Experiments

[Experiment records](experiments/README.md): CPU runtime and memory measurements for ATLAS, NODLINK, CAPTAIN, and a MORSE-style rule baseline, with input sizes, configurations, and measurement limits.

## Contributing

Contributions of papers, datasets, tools, and bibliographic corrections are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md).

## Citation

Use [CITATION.cff](CITATION.cff) to cite this collection, and cite the original papers for research claims. Original organizational content is licensed under [CC BY 4.0](LICENSE).
