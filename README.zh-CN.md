# OCC Paper Atlas · 占据感知论文索引

[English](README.md) · [查权重](guides/files.md) · [核查说明](guides/evidence.md) · [下载 CSV](data/papers.csv) · [补充与纠错](CONTRIBUTING.md)

按研究任务查论文、实现和模型文件。最近一次核查日期为 2026-12-29。共 **423 篇**，其中 **208 篇**查到公开实现，**102 篇**至少核查过一个代表性模型文件。

## 按研究任务浏览

| 方向 | 论文 | 公开实现 | 文件已核 |
|---|---:|---:|---:|
| [A · 三维占据与语义场景补全](topics/3d-occupancy.md) | 254 | 136 | 71 |
| [B · 四维占据、预测与生成](topics/4d-world-models.md) | 86 | 49 | 31 |
| [C · 机器人建图与导航](topics/robot-mapping.md) | 53 | 13 | 0 |
| [D · 隐式占据场与形状](topics/implicit-fields.md) | 10 | 4 | 0 |
| [E · 占据表示的下游应用](topics/downstream.md) | 20 | 6 | 0 |

**按发表年份浏览**　[2027](years/2027.md) (3) · [2026](years/2026.md) (144) · [2025](years/2025.md) (133) · [2024](years/2024.md) (94) · [2023](years/2023.md) (49)

**按标题关键词浏览**　[世界模型](topics/world-models.md) (18) · [全景、实例与跟踪](topics/panoptic.md) (16) · [开放词汇与语言](topics/open-vocabulary.md) (26) · [生成与扩散](topics/generation.md) (28) · [高斯表示与泼溅](topics/gaussians.md) (38) · [未来预测与运动](topics/forecasting.md) (41) · [自监督与蒸馏](topics/supervision.md) (39) · [效率与稀疏方法](topics/efficiency.md) (79)

每篇论文有一个主分类。关键词专题可以重叠，也可能遗漏标题中没有出现相应词汇的论文。年份沿用会议或期刊的发表年份，包括提前列入下一届会议的条目。

## 选基线时怎么用

- [优先复核的 61 篇论文](guides/strong.md) 同时具备可确认的实现、可识别的代码许可与模型文件证据。请再核对实际运行条件。
- [已核查的模型文件](guides/files.md) 按年份列出论文、实现、代表性权重和文件检查方式。先看任务、数据集与传感器配置，再看下载条件。
- [待补权重](guides/follow-up.md) 收录有实现但模型尚待核实的论文，以及版本或组件受限的条目。
- 在 [离线检索页](index.html) 点击 **Download raw file** 并打开下载的 HTML。可按任务、年份、会议、资源状态筛选，也可搜索仓库名并导出选中的 CSV。

代码列中的 source 表示查到实现，project-page 只表示项目展示页，unconfirmed 表示尚未确认。权重列的 structure 表示已读取代表性文件并核对结构。component-only 和 dataset-limited 分别提示组件或数据集限制。文件可读无法保证模型能直接运行、复现指标或可商用。以 DynamicCity 为例，[备用包](https://github.com/3DTopia/DynamicCity/issues/9)内只有 CARLA 检查点，使用 nuScenes 前需先看[作者的兼容性说明](https://github.com/3DTopia/DynamicCity/issues/12)。

[核查方法](guides/evidence.md) · [数据来源与使用条件](SOURCES.md) · [如何提交更正](CONTRIBUTING.md)

本库保存索引与公开链接。论文、实现、数据和模型均由上游维护。引用单个条目时请注明论文编号、原文链接、核查日期与对应的上游版本。
