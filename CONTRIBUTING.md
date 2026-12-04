# Contributing

感谢帮助维护 [zer0ptr/awesome-llm-log-analysis](https://github.com/zer0ptr/awesome-llm-log-analysis)。

## 添加论文或更正书目

1. 在 `data/papers.json` 中添加或修改记录。每篇使用唯一、稳定的 `id`，保留英文标题和原始论文 URL。预印本、会议版本、在线出版年与卷期年有差异时写入 `note`，不要静默覆盖原记录。
2. 提供作者、年份、实际 venue、关键词、主分类、次分类、来源位置、核验状态和证据 URL。信息未能确认时使用 `Not reported（待核验）`，不要猜测。
3. 用中文说明问题、机制、效果和解决边界。数值结论应给出论文版本、节/表/图位置及指标定义；区分论文报告、实现测量与实际部署。
4. 每篇只设一个主分类，以主要贡献为准。Agent、安全日志等次分类通过交叉链接呈现；传统解析和压缩不应标为 LLM Agent。
5. 执行下方维护命令。检查外链报告并人工确认目标标题；HTTP 403、超时或验证页应标为未核验，不直接删文献。
6. 重新生成 `resources/inventory.md` 并更新 `VALIDATION.md`，通过官方仓库的 pull request 提交可审阅修改。

完整条目格式如下。详细论文正文为手工维护内容；修改正文时同步更新 `data/papers.json` 中对应字段，验证器会比较两者。生成器只更新标记区域内的导航和索引，不创建或覆盖完整论文条目。

```markdown
#### [Paper Title](Original Paper URL) (Year)

Authors: Author names / Not reported（待核验）

Venue: Conference / Journal / arXiv preprint

Keywords: Keyword 1, Keyword 2, Keyword 3

问题：

研究问题与动机。

方法：

具体机制、输入输出、工作流与技术贡献。

效果：

数据集、指标、测量条件与作者报告结果；未知数字不填写。

解决程度与局限：

实际解决的范围、依赖、未解决问题与泛化限制。
```

## 数据集、基准与工具

在对应索引提供原作者入口、任务、输入/标注、可用性、许可及关联论文。未知许可明确写“待核验”。不要上传论文 PDF、受限日志、凭据或未经授权的数据。更新失效链接时保留原 URL 和替换理由，不将同名项目视为同一论文。

## 实验记录

新实验至少记录输入来源、截取方法、原始/转换后数量、版本与提交、机器配置、线程、训练配置、缓存状态、计时起止、峰值内存口径、运行日志和准确性指标。缺失字段标明待补充。分阶段耗时之和与连续端到端测量分别报告；模拟数据、作者缓存、自训练模型和作者模型分别记录。耗时低不能推出检测有效。

实验更正应标明测量条件、运行证据及与历史结果的关系。计算成本和检测准确性应分别评估。

## Attribution

原创整理内容贡献采用 [CC BY 4.0](LICENSE)；第三方作品沿用原许可。引用具体研究请引用原论文，不以本索引代替论文引用。

## Repository maintenance

Python 3.10+ and the standard library are sufficient. Run commands from the repository root:

```console
python scripts/generate_index.py
python scripts/validate_metadata.py
python -m unittest discover -s tests -v
python scripts/generate_index.py --check
python scripts/check_links.py --local-only
```

`generate_index.py` updates the marked regions in the homepage, paper category indexes, and bibliographic inventory. Keep manually written introductions and complete research entries outside these regions. When adding a paper, add its full entry and stable anchor to the appropriate category page as well as its structured record. A new category requires an entry in `scripts/catalog.py` and a page containing both `category-index` and `cross-references` marker pairs.

For external links, run `python scripts/check_links.py`. Results are saved in `maintenance/validation/link-check.json`; local defects fail the command, while external errors are reported separately and remain advisory. Historical maintenance links are excluded from external checks. Archive a useful previous report before replacing it, then update [VALIDATION.md](VALIDATION.md) and the [detailed report](maintenance/validation/latest-report.md). HTTP success, accessibility, bibliographic verification, and full-text verification are separate evidence levels.

`data/papers.json` is the sole editable structured catalog. `resources/inventory.md` is its generated provenance view. Tests check the current data, unique full entries, category references, local links, deterministic generation, and preservation of manual sections. The immutable refactoring baseline in `maintenance/validation/baseline.json` guards the original paper metadata and summaries; editorial amendments are recorded with exact before/after text and rationale in `maintenance/editorial/paper-changes.json`; scientific corrections require supporting evidence and an explicit baseline review.

Directories: `papers/`, `benchmarks/`, `datasets/`, `tools/`, and `experiments/` contain research material; `resources/` contains provenance; `scripts/` and `tests/` contain maintenance code; `maintenance/` contains detailed internal records. GitHub Actions runs offline checks on pushes and pull requests, without requiring external websites to be available.
