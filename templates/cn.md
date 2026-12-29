# OCC Paper Atlas · 占据感知论文索引

[English](README.md) · [查权重](guides/files.md) · [核查说明](guides/evidence.md) · [下载 CSV](data/papers.csv) · [补充与纠错](CONTRIBUTING.md)

按研究任务查论文、实现和模型文件。最近一次核查日期为 {day}。共 **{total} 篇**，其中 **{sources} 篇**查到公开实现，**{verified} 篇**至少核查过一个代表性模型文件。

## 按研究任务浏览

{topics}

**按发表年份浏览**　{years}

**按标题关键词浏览**　{lenses}

每篇论文有一个主分类。关键词专题可以重叠，也可能遗漏标题中没有出现相应词汇的论文。年份沿用会议或期刊的发表年份，包括提前列入下一届会议的条目。

## 选基线时怎么用

- [优先复核的 {strong} 篇论文](guides/strong.md) 同时具备可确认的实现、可识别的代码许可与模型文件证据。请再核对实际运行条件。
- [已核查的模型文件](guides/files.md) 按年份列出论文、实现、代表性权重和文件检查方式。先看任务、数据集与传感器配置，再看下载条件。
- [待补权重](guides/follow-up.md) 收录有实现但模型尚待核实的论文，以及版本或组件受限的条目。
- 在 [离线检索页](index.html) 点击 **Download raw file** 并打开下载的 HTML。可按任务、年份、会议、资源状态筛选，也可搜索仓库名并导出选中的 CSV。

代码列中的 source 表示查到实现，project-page 只表示项目展示页，unconfirmed 表示尚未确认。权重列的 structure 表示已读取代表性文件并核对结构。component-only 和 dataset-limited 分别提示组件或数据集限制。文件可读无法保证模型能直接运行、复现指标或可商用。以 DynamicCity 为例，[备用包](https://github.com/3DTopia/DynamicCity/issues/9)内只有 CARLA 检查点，使用 nuScenes 前需先看[作者的兼容性说明](https://github.com/3DTopia/DynamicCity/issues/12)。

[核查方法](guides/evidence.md) · [数据来源与使用条件](SOURCES.md) · [如何提交更正](CONTRIBUTING.md)

本库保存索引与公开链接。论文、实现、数据和模型均由上游维护。引用单个条目时请注明论文编号、原文链接、核查日期与对应的上游版本。
