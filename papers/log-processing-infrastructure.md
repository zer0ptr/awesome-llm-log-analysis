# Log Processing Infrastructure

[论文索引](README.md) · [返回主页](../README.md) · [来源清单](../resources/inventory.md)

非 LLM 基础设施：解析、压缩与检索。每篇论文仅在主分类保存完整条目。

<!-- BEGIN GENERATED: category-index -->

- [Logram: Efficient Log Parsing Using n-Gram Dictionaries](#logram) (2020) — n-gram 字典解析与 Spark 扩展。
- [Drain: An Online Log Parsing Approach with Fixed Depth Tree](#drain) (2017) — 固定深度树的在线日志解析。
- [LogCrisp: Fast Aggregated Analysis on Large-scale Compressed Logs by Enabling Two-Phase Pattern Extraction and Vectorized Queries](#logcrisp) (2025) — 近 7TB 压缩日志上的聚合查询。
- [LogCloud: Fast Search of Compressed Logs on Object Storage](#logcloud) (2025) — 对象存储上压缩日志的全文检索。
- [On the Feasibility of Parser-based Log Compression in Large-Scale Cloud Systems](#logreducer) (2021) — 面向数值变量的日志压缩。
- [LogShrink: Effective Log Compression by Leveraging Commonality and Variability of Log Data](#logshrink) (2024) — 利用日志共性与变化性的压缩机制。

<!-- END GENERATED: category-index -->

<a id="logram"></a>

#### [Logram: Efficient Log Parsing Using n-Gram Dictionaries](https://arxiv.org/abs/2001.03038) (2020)

Authors: Hetong Dai; Heng Li; Weiyi Shang; Tse-Hsun Chen; Che-Shao Chen

Venue: IEEE TSE（2020 在线版本）

Keywords: n-gram 字典解析与 Spark 扩展

问题：

原始日志通常是非结构化文本，无法直接用于后续分析。传统解析方法在日志量不断增加时，可能面临较高的处理成本。

方法：

Logram 使用 n-gram 字典进行日志解析，通过分析日志中连续词语的统计特征，识别固定模板和动态参数，将原始文本转化为结构化日志。它还支持在线解析，并将算法部署到 Spark 上实现分布式处理。

效果：

作者在 16 个公开日志数据集上进行实验。相较于第二快的方法，Logram 的运行效率提高了 1.8 至 5.1 倍；在 Spark 环境中，随着节点数量增加，系统表现出接近线性的扩展能力，而且没有明显损失解析准确率。

解决程度与局限：

它主要解决日志解析的效率与扩展问题，而不是攻击检测、因果关系分析或攻击故事重建，并证明了分布式扩展能力。

来源与核验：用户调研记录 L50。书目已核对；结果保留用户记录。[原始来源](https://ece.uwaterloo.ca/~wshang/pubs/HetongTSE2020.pdf)。

核验备注：年份沿用原记录及 2020 在线版本，不混作最终卷期年。

<a id="drain"></a>

#### [Drain: An Online Log Parsing Approach with Fixed Depth Tree](https://jiemingzhu.github.io/pub/pjhe_icws2017.pdf) (2017)

Authors: Pinjia He; Jieming Zhu; Zibin Zheng; Michael R. Lyu

Venue: IEEE ICWS 2017

Keywords: 固定深度树的在线日志解析

问题：

传统日志解析通常采用离线批处理，需要先收集日志再统一解析。当日志持续产生、数量不断增加时，批处理会带来延迟和计算成本。

方法：

Drain 设计了固定深度的解析树，将日志解析过程组织为一系列规则化的匹配步骤。新日志到达时，系统可以沿着解析树快速寻找对应模板，并动态更新模板集合，因此能够以流式方式处理日志。

效果：

作者在 5 个真实日志数据集、超过 1,000 万条原始日志上进行评估。Drain 在其中 4 个数据集上取得最高解析准确率，在另一个数据集上表现接近最佳；与当时最先进的在线解析器相比，运行时间改善了 51.85%—81.47%。

解决程度与局限：

Drain 适合持续到达的系统日志解析，但它不是异常检测器，也不会主动判断某条日志是否与攻击相关。它的固定深度树也不意味着可以无条件适应所有新日志格式。

来源与核验：用户调研记录 L55。书目已核对；结果保留用户记录。[原始来源](https://netman.aiops.org/~peidan/ANM2023/6.LogAnomalyDetection/phe_icws2017_drain.pdf)。

<a id="logcrisp"></a>

#### [LogCrisp: Fast Aggregated Analysis on Large-scale Compressed Logs by Enabling Two-Phase Pattern Extraction and Vectorized Queries](https://www.usenix.org/system/files/atc25-wei.pdf) (2025)

Authors: Junyu Wei; Guangyan Zhang; Junchao Chen; Qi Zhou

Venue: USENIX ATC 2025

Keywords: 近 7TB 压缩日志上的聚合查询

问题：

云平台每天会生成大量日志，直接存储和查询成本很高。压缩可以节省空间，但压缩后的日志又会增加查询难度，尤其是需要按变量前缀、后缀或数值进行聚合分析时。

方法：

LogCrisp 使用两阶段模式提取。离线阶段提取全局结构 Sketch，在线阶段针对每个日志块提取更具体的 Specs；同时使用 AVX SIMD 指令优化数值编码日志的前缀、后缀查询。这样可以兼顾全局查询能力和局部过滤效率。

效果：

在 13 类日志、总计近 7TB 的生产及公开数据上测试。相较于 CLP 和 LogGrep，聚合分析分别快 15.32 倍和 4.65 倍；日志摄取速度最高提升 3.8 倍，同时保持接近的压缩率。

解决程度与局限：

这是目前找到的最直接的大规模日志处理证据之一。它证明了压缩日志上的聚合查询可以在近 7TB 数据上进行评估，但它并不负责异常检测、攻击关联或攻击故事重建。论文中的聚合查询性能也不能直接代表任意复杂检索任务的性能。

来源与核验：用户调研记录 L60。书目已核对；结果保留用户记录。[原始来源](https://www.usenix.org/system/files/atc25-wei.pdf)。

<a id="logcloud"></a>

#### [LogCloud: Fast Search of Compressed Logs on Object Storage](https://www.vldb.org/pvldb/vol18/p2362-wang.pdf) (2025)

Authors: Ziheng Wang; Junyu Wei; Alex Aiken; Guangyan Zhang; Jacob O. Tørring; Rain Jiang; Chenyu Jiang; Wei Xu

Venue: PVLDB 18(8), 2025

Keywords: 对象存储上压缩日志的全文检索

问题：

大型组织每天产生 TB 级日志。传统方案通常在两种选择之间权衡：建立专门的全文索引服务器，查询快但存储成本高；或者将压缩日志放在对象存储中，存储便宜但查询慢。

方法：

LogCloud 在压缩日志上建立倒排索引，利用改进的 FM-index，使系统可以直接从对象存储检索，而不必依赖专门的索引服务器。它的目标是同时降低存储和搜索成本。

效果：

在五个公开数据集和五个生产日志数据集上评估，论文报告系统可以扩展到 TB 级数据。

解决程度与局限：

这项工作主要解决压缩日志的全文搜索，不负责语义理解和攻击链推断

来源与核验：用户调研记录 L65。书目已核对；结果保留用户记录。[原始来源](https://www.vldb.org/pvldb/vol18/p2362-wang.pdf)。

核验备注：出版元数据将 Cloud 的小写 l 显示成大写 I；以原论文 PDF 标题为准。

<a id="logreducer"></a>

#### [On the Feasibility of Parser-based Log Compression in Large-Scale Cloud Systems](https://www.usenix.org/conference/fast21/presentation/wei) (2021)

Authors: Junyu Wei; Guangyan Zhang; Yang Wang; Zhiwei Liu; Zhanyang Zhu; Junchao Chen; Tingtao Sun; Qi Zhou

Venue: USENIX FAST 2021

Keywords: 面向数值变量的日志压缩

问题：

现有日志压缩方法经常利用日志模板消除重复内容，但在真实生产日志中，数字、时间戳等变量值占据了大量空间，传统通用压缩算法不一定能充分利用它们之间的规律。

方法：

LogReducer 首先分析生产日志中模板与变量的实际分布，随后设计了三种优化：差分时间戳编码、变量相关性识别和弹性编码。核心思路是针对日志中的数值变量设计专门的压缩方式，而不是只压缩重复字符串。

效果：

在 18 类生产日志和 16 类公开日志上进行评估。作者报告其在绝大多数场景下取得最高压缩率，并且在大型日志上的速度可以与追求高压缩率的通用压缩算法相当。论文指出其合作云平台每天可以生成 PB 级日志。

解决程度与局限：

LogReducer 解决的是日志存储空间和压缩效率问题，不提供日志语义检索或攻击检测。生产环境的 PB 级日志生成量也不能被误写成 LogReducer 单机处理 PB 数据的实验结果。

来源与核验：用户调研记录 L70。书目已核对；结果保留用户记录。[原始来源](https://www.usenix.org/conference/fast21/presentation/wei)。

<a id="logshrink"></a>

#### [LogShrink: Effective Log Compression by Leveraging Commonality and Variability of Log Data](https://arxiv.org/abs/2309.09479) (2024)

Authors: Xiaoyun Li; Hongyu Zhang; Van-Hoang Le; Pengfei Chen

Venue: ICSE 2024

Keywords: 利用日志共性与变化性的压缩机制

问题：

生产日志存在大量共同结构，也包含不断变化的变量内容。传统压缩方法可能无法充分利用这种结构性重复，导致存储成本较高。

方法：

LogShrink 从日志数据的共性与变化性出发，设计面向日志内容的压缩机制，目标是在保留日志信息的同时减少存储空间。论文属于日志存储与压缩方向，而非异常检测或 Agent 调查。

效果：

公开记录确认该论文发表于 ICSE 2024，研究背景涉及生产环境中 PB 级日志存储问题；当前检索到的摘要没有完整提供可核验的具体压缩率、吞吐量和硬件配置，因此本轮暂不填写这些数字。

解决程度与局限：

适合纳入日志存储技术对比，但在取得论文全文并核对实验表格之前，不宜将其与 LogCrisp 的 7TB 实验直接比较。

来源与核验：用户调研记录 L75。书目已核对；结果保留用户记录。[原始来源](https://orbilu.uni.lu/bitstream/10993/68823/1/3597503.3608129.pdf)。

核验备注：原记录保留摘要核验限制；本轮另确认 ICSE 2024 作者版，未添加新实验数字。

<!-- BEGIN GENERATED: cross-references -->



<!-- END GENERATED: cross-references -->
