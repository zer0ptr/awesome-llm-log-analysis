# Datasets

[返回主页](../README.md) · [基准](../benchmarks/README.md) · [用户实验](../experiments/README.md)

以下为输入材料中出现的数据资源导航。本仓库不镜像数据，也不将“可访问”解释为可任意再分发；具体版本、许可与下载条件均以原项目为准，未逐项核验许可。

| Dataset / family | Purpose | Source | Current evidence / boundary |
|---|---|---|---|
| CyberClear | 单步行为与多阶段 APT 溯源 | [项目页](https://cyberclear-bench.github.io/cyberclear/) · [原论文 §3](https://arxiv.org/html/2609.32424) | 来源包括 PROVCON、CAM-LDS；标注经模型生成、自动检查和专家审查。完整发布状态待原项目更新 |
| Loghub | 系统日志解析、异常检测、压缩等 | [Loghub](https://github.com/logpai/loghub) | 每个子集标注、规模和适用任务不同；不能将所有日志视为具有攻击真值 |
| AIOps 2022 / TrainTicket / FAMOS-Mall | 微服务根因定位 | [AMER-RCL 原论文](https://arxiv.org/abs/2601.02732) | 当前记录只确认论文使用情况；具体版本、下载和许可待核验 |
| DARPA TC / THEIA / OpTC | 系统审计与 provenance 调查 | [OCR-APT 作者仓库](https://github.com/CoDS-GCS/OCR-APT) · [ANCHOR 原论文](https://arxiv.org/abs/2609.36494) | TC3、E3/E5 与 OpTC 不是同一个划分；用户 THEIA 输入为他人整理的前 10 万条，来源校验和未提供 |
| ATLAS S1/S2/S3/S4 | 基于序列的攻击调查 | [ATLAS 作者仓库](https://github.com/purseclab/ATLAS) | 作者缓存与重新解析输出数量不同，详见用户实验 |
| ATLASv2 | 扩展 ATLAS 场景的审计日志 | [数据论文](https://arxiv.org/abs/2401.01341) | 用户只测试他人整理版本的前 10 万条，不代表完整数据 |
| NODLINK Ubuntu / Windows 10 / Windows Server 2012 | provenance 异常检测 | [作者 Simulated-Data](https://github.com/PKU-ASAL/Simulated-Data) · [用户实验说明](../experiments/README.md) | 原项目为模拟攻击数据；用户正常/异常各取前 10 万条。实测文件是否对应此公开版本仍待确认 |
| APT29 两天日志 | 格式转换与默认规则检测 | [用户实验说明](../experiments/README.md) | 来源版本、每日输入数量和标签待补充 |
| 模拟 Windows 日志 | 格式转换与规则运行成本 | [用户实验说明](../experiments/README.md) | 两份模拟数据各前 10 万条；不当作真实 Windows 攻击集 |
| LANL 公开预处理登录日志 | 关系表构建成本 | [用户实验说明](../experiments/README.md) | 用户处理 4,934 万条；预处理版本及来源 URL 尚未提供；未做攻击检测评测 |

收录新数据时请给出原始发布页、版本/日期、文件哈希、规模、实体/事件粒度、采样方法、标注和许可。现有用户实验所缺文件来源不可用同名公开数据猜补。
