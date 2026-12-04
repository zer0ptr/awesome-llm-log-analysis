# Documentation audit — 2026-12-04

| File | Problematic expression | Problem type | Proposed change |
|---|---|---|---|
| `experiments/README.md` | “用户提供的实验记录”“粘贴产生的重复表格” | Conversation and production history | Introduce CPU runtime/memory measurements; organize configurations, measurements, and limitations |
| `experiments/README.md` | “版本号逐字沿用用户记录，未在此安装验证” | Session-based disclaimer | State that environment versions lack an independently verifiable execution record |
| `experiments/README.md` | “原记录称环境保持原记录” | Circular source attribution | Identify missing CAPTAIN dependency versions explicitly |
| `README.md` | “user-provided measurements” | Conversation attribution | Use “CPU runtime and memory measurements” |
| `VALIDATION.md` | “all 88 summary fields preserved”“GitHub CI has not run” | Refactoring report / stale execution status | Report record consistency and dated local checks; keep execution history in maintenance logs |
| `CONTRIBUTING.md` | “本次整理没有重跑模型” | Document-production history | Require traceable execution evidence and distinguish runtime from accuracy |
| `papers/*.md` | “用户调研记录”“结果保留用户记录” | Repeated conversational provenance | Retain line references under neutral literature-note attribution and explicit evidence status |
| `papers/general-log-analysis.md` | “这篇论文对我们非常重要” | First-person evaluation | Describe the relevance of parser efficiency and its scope |
| `papers/log-processing-infrastructure.md` | “因此本轮暂不填写这些数字” | Session narration | State which metrics remain unverified |
| `papers/apt-analysis.md` | “此处不转录尚未逐格复核” | Editorial procedure | State the unresolved result-table verification boundary |
| `papers/alert-analysis.md`, `papers/system-debug-logs.md` | “arXiv+1”“Orbilu+1” | Search citation artifacts | Remove artifacts; retain the paper links and all experimental values |
| `benchmarks/README.md` | “用户已运行样本” | Conversation attribution | Separate benchmark evaluation from implementation-cost measurements |
| `datasets/README.md` | “以下为输入材料中出现的”“用户实验” | Material-production framing | Describe dataset tasks, sampling, availability, and version uncertainty directly |
| `tools/README.md` | “此处没有安装或运行”“公开入口已找到” | Session progress | State implementation scope and evidence gaps |
| `resources/*.md` | “supplied titles”“任务说明” | Conversation attribution | Use bibliographic titles, literature-note locations, and original-paper references |
| `maintenance/validation/initial-report.md` | Attachment/session narration | Historical report prose | Retain numerical checks, access errors and URL history in a neutral evidence log |
| `maintenance/validation/latest-report.md` | Repeated migration-completion narrative | Task report | Keep concise validation status and links to archived technical history |

Scope: all 20 existing Markdown documents, including the two maintenance reports. Research uses of “构建” (for example, graph or benchmark construction), source attribution to original authors, and methodological limits are retained. Historical command output and machine reports remain evidence records.

Measurements and bibliographic facts are outside the editorial scope. The paper ledger records exact wording changes; the original refactoring baseline remains immutable. Numeric table cells, environment versions, input counts and measurement boundaries are checked separately.

## Checks

- [Preservation comparison](preservation.json): 22 paper identities, bibliographic fields, categories, problem statements and methods unchanged; all 150 experimental numeric/unit tokens and 106 table tokens match the baseline.
- [Measurement fingerprint](measurement-baseline.json): environment/configuration lines and numeric values checked without conflating citation artifacts with measurements.
- [Command output](../validation/commands.log): 20 tests passed; generated indexes match the catalog; local Markdown links resolve.

Public prose has no remaining conversation attribution or session narration. Quoted examples in this audit and dated technical logs remain historical evidence. Bibliographic uncertainties and incomplete experimental evidence remain explicit; the earlier external-access report is dated separately.
