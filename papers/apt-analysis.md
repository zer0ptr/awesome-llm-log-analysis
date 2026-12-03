# APT Analysis & Attack Provenance

[论文索引](README.md) · [返回主页](../README.md) · [来源清单](../resources/inventory.md)

APT 行为关联、攻击链重建与因果证据。每篇论文仅在主分类保存完整条目。

<!-- BEGIN GENERATED: category-index -->

- [SLEUTH: Real-time Attack Scenario Reconstruction from COTS Audit Data](#sleuth) (2017) — 审计依赖图与标签传播攻击场景重建。
- [TRACE: Enterprise-Wide Provenance Tracking for Real-Time APT Detection](#trace) (2021) — 跨主机企业级因果证据跟踪。
- [MotifTrace: Multi-stage Attack Investigation via Automated Stage Discovery and Path Reconstruction on Provenance Graphs](#motiftrace) (2026) — 自动阶段发现与攻击路径重建。
- [OCR-APT: Reconstructing APT Stories from Audit Logs using Subgraph Anomaly Detection and LLMs](#ocr-apt) (2025) — 异常子图检测与 LLM 攻击故事重建。
- [Know the Normal, Track the Attack: Context-Grounded and Stateful LLM Investigation over System Provenance](#anchor) (2026) — 带环境基线与跨窗口状态的 LLM 调查。
- [A Multi-source Log Semantic Analysis-based Attack Investigation Approach](#multi-source) (2025) — 应用日志与系统日志的语义融合调查。
- [CyberClear: A Benchmark for LLM Agent Systems on APT Attack Chain Provenance](#cyberclear) (2026) — 长上下文 APT 攻击链溯源基准与 CyberProvenance。

<!-- END GENERATED: category-index -->

<a id="sleuth"></a>

#### [SLEUTH: Real-time Attack Scenario Reconstruction from COTS Audit Data](https://www.usenix.org/system/files/conference/usenixsecurity17/sec17-hossain.pdf) (2017)

Authors: Md Nahid Hossain; Sadegh M. Milajerdi; Junao Wang; Birhanu Eshete; Rigel Gjomemo; R. Sekar; Scott D. Stoller; V. N. Venkatakrishnan

Venue: USENIX Security 2017

Keywords: 审计依赖图与标签传播攻击场景重建

问题：

企业主机产生大量系统审计事件，单独观察某个进程、文件或网络活动，很难还原攻击者的完整操作过程。研究希望从普通商用操作系统产生的审计数据中，实时重建攻击场景。

方法：

SLEUTH 将审计日志转换为平台无关的内存依赖图，再使用基于标签传播的技术开展攻击检测、攻击源定位和影响分析，最终将攻击步骤组织成便于分析人员理解的图结构。

效果：

系统参与了 DARPA 组织的红蓝对抗评估，并成功检测和重建 Windows、FreeBSD 和 Linux 主机上的红队攻击。

解决程度与局限：

主要解决单主机审计数据上的攻击场景重建问题，证明了依赖图用于攻击调查的可行性。但它没有 LLM Agent 组件，也不能直接解决大规模跨主机攻击关联问题。

来源与核验：用户调研记录 L81。书目已核对；结果保留用户记录。[原始来源](https://www.usenix.org/system/files/conference/usenixsecurity17/sec17-hossain.pdf)。

<a id="trace"></a>

#### [TRACE: Enterprise-Wide Provenance Tracking for Real-Time APT Detection](https://doi.org/10.1109/TIFS.2021.3098977) (2021)

Authors: Hassaan Irshad; Gabriela Ciocarlie; Ashish Gehani; Vinod Yegneswaran; Kyu Hyung Lee; Jignesh Patel; Somesh Jha; Yonghwi Kwon; Dongyan Xu; Xiangyu Zhang

Venue: IEEE TIFS 2021

Keywords: 跨主机企业级因果证据跟踪

问题：

单主机审计数据只能展示局部行为，难以还原攻击在企业网络中跨主机传播的过程。同时，细粒度审计数据会带来显著的时间和空间开销，需要在跟踪完整性与系统性能之间取得平衡。

方法：

TRACE 通过静态分析识别程序单元及单元间依赖，使输出事件的 provenance 能够包含同一程序单元内的输入事件，再将不同主机收集到的 provenance 信息整合，构建分布式企业级因果图。

效果：

作者记录了四年系统演进过程，系统调用覆盖从 47 种增加到 66 种，时间和空间开销分别降低超过一个和两个数量级。在五次独立对抗评估中，事后分析显示 TRACE 提供的证据足以检测超过 80% 的攻击阶段；最后一次评估中的时间和空间开销分别为 18% 和 10%。

解决程度与局限：

主要解决企业环境下的 provenance 收集和跨主机跟踪问题，为攻击检测提供因果证据。但它并非直接生成完整攻击故事的 LLM 系统，且依赖系统层审计和静态分析，不能直接覆盖所有应用日志、DEBUG 日志和业务告警。

来源与核验：用户调研记录 L86。书目已核对；结果保留用户记录。[原始来源](https://kyuhlee.github.io/)。

核验备注：初查作者 PDF https://hassaanirshad.com/publications/TIFS-2021.TRACE.pdf 实时返回 404；保留此历史地址说明，改用作者主页指向的正式 DOI。作者主页确认题名、作者与 TIFS 2021。

<a id="motiftrace"></a>

#### [MotifTrace: Multi-stage Attack Investigation via Automated Stage Discovery and Path Reconstruction on Provenance Graphs](https://link.springer.com/article/10.1186/s42400-026-00651-x) (2026)

Authors: Chen Chen; Yunchun Li; Zhi Qiao; Fengxu Lin; Mingyuan Xia; Hao Chen; Wei Li

Venue: Cybersecurity 9, article 241 (2026)

Keywords: 自动阶段发现与攻击路径重建

问题：

多阶段攻击可能持续较长时间，攻击阶段之间既有时间联系，也有因果联系。过度依赖已知攻击知识或只围绕局部告警分析，可能遗漏与告警相距较远的关键活动。

方法：

MotifTrace 分为两个阶段。MotifEmbed 从 provenance graph 中学习边的表示，并根据时间子图模式自动划分行为阶段；PathRank 再在各阶段中寻找关键攻击路径，最后利用共享实体将不同阶段连接起来。

效果：

作者在六个不同复杂度的攻击活动上进行评估，包括 DARPA Transparent Computing 数据。论文报告多阶段重建的平均 Macro-F1 为 0.88，较对比方法提升超过 21%。

解决程度与局限：

主要解决 provenance graph 上的自动攻击阶段发现和路径重建问题，减少对预先定义攻击知识的依赖。但它仍依赖 provenance graph 作为输入，不能替代原始日志采集和解析；六个攻击活动的实验也不足以证明其适用于任意真实企业日志。

来源与核验：用户调研记录 L96。书目已核对；结果保留用户记录。[原始来源](https://link.springer.com/article/10.1186/s42400-026-00651-x)。

核验备注：出版方题名采用句首大小写，保留用户记录的标题大小写。

<a id="ocr-apt"></a>

#### [OCR-APT: Reconstructing APT Stories from Audit Logs using Subgraph Anomaly Detection and LLMs](https://arxiv.org/abs/2510.15188) (2025)

Authors: Ahmed Aly; Essam Mansour; Amr Youssef

Venue: ACM CCS 2025

Keywords: 异常子图检测与 LLM 攻击故事重建

问题：

传统 provenance 图异常检测容易受到文件路径、IP 等节点属性影响，可能将无关行为错误关联起来。同时，检测器输出的异常子图通常比较粗糙，分析人员仍需要人工理解攻击过程。

方法：

OCR-APT 首先使用图神经网络进行子图异常检测，重点学习节点周围的行为模式，而不是只依赖容易变化的属性。随后，LLM 逐步分析检测出的子图，重建多阶段攻击故事，并在继续分析下一个阶段前验证当前阶段。

效果：

作者在 DARPA TC3、OpTC 和 NODLINK 数据集上进行评估，报告其在检测准确率和告警可解释性方面优于对比系统。

解决程度与局限：

主要解决 provenance graph 上的异常子图检测和 LLM 辅助攻击故事重建问题。但 LLM 的阶段性验证不应自动等同于严格的事实验证，仍需要检查每个故事节点是否有可追溯的原始事件支持；论文也没有证明 TB 级吞吐量能力。

来源与核验：用户调研记录 L101。书目已核对；结果保留用户记录。[原始来源](https://github.com/CoDS-GCS/OCR-APT/blob/main/README.md)。

<a id="anchor"></a>

#### [Know the Normal, Track the Attack: Context-Grounded and Stateful LLM Investigation over System Provenance](https://arxiv.org/abs/2609.36494) (2026)

Authors: Lijie Zheng; Ji He; Ying Wang; Huang Zhang; Yulong Shen

Venue: arXiv preprint

Keywords: 带环境基线与跨窗口状态的 LLM 调查

问题：

直接让 LLM 阅读局部异常子图，可能把正常系统活动误解为攻击；同时，在分析不同时间窗口时容易丢失上下文，错误拼接分散的证据。

方法：

ANCHOR 将证据筛选与 LLM 推理结合。首先根据关系类型校准异常判断，再利用少见的关系角色模式连接不同时间窗口的证据；随后维护 Deployment Context 和 Case Context，分别记录正常环境行为基线和当前调查状态，并通过带置信度门控的 Attack-Tracking Cache 保存调查信息。

效果：

在六个 DARPA Transparent Computing E3/E5 数据集、三个操作系统上评估。作者报告其 IoC 恢复和攻击阶段归因优于 provenance 分析基线，并称完整一天的审计数据可以在美元级 API 成本下完成处理。

解决程度与局限：

主要解决跨时间窗口的证据连续性和状态化 LLM 调查问题。但该工作为预印本，成本表现依赖论文采用的模型、调用方式和数据条件，不能直接作为实际比赛预算的估算依据。

来源与核验：用户调研记录 L106。书目已核对；结果保留用户记录。[原始来源](https://arxiv.org/abs/2609.36494)。

核验备注：原记录以 ANCHOR: 为方法名前缀；正文展示经核对的原论文标题，原记录标题另列保留。

原记录标题：ANCHOR: Know the Normal, Track the Attack: Context-Grounded and Stateful LLM Investigation over System Provenance（2026，预印本）

<a id="multi-source"></a>

#### [A Multi-source Log Semantic Analysis-based Attack Investigation Approach](https://www.sciencedirect.com/science/article/pii/S0167404824006096) (2025)

Authors: Yubo Song; Kanghui Wang; Xin Sun; Zhongyuan Qin; Hua Dai; Weiwei Chen; Bang Lv; Jiaqi Chen

Venue: Computers & Security 150, 104303 (2025)

Keywords: 应用日志与系统日志的语义融合调查

问题：

单一来源日志通常只能反映系统活动的一部分，难以完整捕捉复杂攻击行为之间的因果依赖。应用层事件与操作系统事件之间可能存在仅从单一日志源无法发现的联系。

方法：

作者提出多源日志语义分析方法，将应用日志与操作系统日志整合为 provenance graph，再通过合并重复日志事件、删除不可达节点和清理临时文件节点降低图复杂度。

效果：

论文提出了多源日志融合与图简化机制，但目前可访问的摘要没有完整展示数据集规模、具体准确率和运行资源，因此暂不填写未经核实的数值。

解决程度与局限：

主要解决多源日志融合与攻击调查问题，适合参考其不同日志源之间的语义关联思路。但仍需进一步核对实体统一、跨主机关联和规模化实验。

来源与核验：用户调研记录 L111。书目已核对；结果保留用户记录。[原始来源](https://www.sciencedirect.com/science/article/pii/S0167404824006096)。

核验备注：出版方标题采用句首大小写；保留用户记录大小写及原摘要核验限制。

<a id="cyberclear"></a>

#### [CyberClear: A Benchmark for LLM Agent Systems on APT Attack Chain Provenance](https://arxiv.org/abs/2609.32424) (2026)

Authors: Qi Chen; Fushuo Huo; Hangli Shen; Jingcai Guo; Shuhao Li; Guang Cheng

Venue: arXiv preprint

Keywords: APT, attack-chain provenance, benchmark, Evidence Memory, execution validation

问题：

现有安全 Agent 基准多关注漏洞与 CTF；CyberClear 研究从长上下文防守方日志、在不提供攻击线索时重建 APT 攻击链的能力。输出需包含实体、因果关系、ATT&CK 映射与取证证据。

方法：

CyberProvenance 协调日志分析、攻击验证与检查角色。Evidence Memory 按日志分块积累证据并形成初始 DOT 图；Execution-based Validation 在隔离环境中验证预测步骤的可执行性；Feedback Refinement 保留已验证节点，结合执行反馈与原日志修正不一致步骤。评估包括 DOT 相似度与编译成功率，以及 Single、Loose、Strict、Detail、Scenario 五种语义指标，分别关注单步语义、多步覆盖、时序因果、实体关系细节与整体故事。

效果：

原文 §3 / 表 2 报告 450 个样本（318 单步、132 多步；Easy/Medium/Hard 为 318/122/10），覆盖 89 种行为，来源包括 PROVCON 与 CAM-LDS。标注结合模型生成、自动检查和专家复核。论文报告 CyberProvenance 改善重建质量；此处不转录尚未逐格复核的模型比较表。项目页称完整基准与代码待发表后公开，与论文摘要的可用性说法存在差异。

解决程度与局限：

Hard 仅 10 例，类别与难度不均衡；模型辅助标注和 LLM judge 可能引入相关偏差。步骤可执行不证明历史日志中确实发生，DOT 可编译也不证明因果正确。原文表 2 的分组长度均值与总体均值不一致，暂不引用该总体均值；该基准不证明 TB 级处理能力或企业部署效果。

来源与核验：任务说明 §6；arXiv:2609.32424v1 §3–5。原论文已核对。[原始来源](https://arxiv.org/html/2609.32424v1)。

核验备注：依据 arXiv:2609.32424v1 §3–5、附录 C；发布状态另核对项目页 https://cyberclear-bench.github.io/cyberclear/ 。

<!-- BEGIN GENERATED: cross-references -->

## Cross-references

- [SteinerLog: Prize Collecting the Audit Logs for Threat Hunting on Enterprise Network](../papers/alert-analysis.md#steinerlog) (2022) — 从已有告警关联跨主机攻击活动。

<!-- END GENERATED: cross-references -->
