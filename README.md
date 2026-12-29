# OCC Paper Atlas · 三维与四维占据论文索引

[English](README.en.md) · [高置信资源](guides/strong.md) · [权重核查记录](guides/files.md) · [离线检索](index.html) · [完整 CSV](data/papers.csv)

收录 **423 篇**占据感知、场景补全与世界模型相关论文。其中 **208 篇**查到公开实现，**102 篇**至少核查过一个模型文件。最近一次资源核查为 2026-12-29。

**想找实验基线？** 从[这 61 篇论文](guides/strong.md)开始。每篇都查到了方法实现、可识别的代码许可证和对应的模型文件。选用前，请核对传感器配置、数据集版本和权重许可。

## 按研究方向浏览

| 方向 | 论文 | 公开实现 | 文件已核 |
|---|---:|---:|---:|
| [A · 三维占据与语义场景补全](topics/3d-occupancy.md) | 254 | 136 | 71 |
| [B · 四维占据、预测与生成](topics/4d-world-models.md) | 86 | 49 | 31 |
| [C · 机器人建图与导航](topics/robot-mapping.md) | 53 | 13 | 0 |
| [D · 隐式占据场与形状](topics/implicit-fields.md) | 10 | 4 | 0 |
| [E · 占据表示的下游应用](topics/downstream.md) | 20 | 6 | 0 |

## 按专题和年份浏览

[世界模型](topics/world-models.md) (18) · [全景、实例与跟踪](topics/panoptic.md) (16) · [开放词汇与语言](topics/open-vocabulary.md) (26) · [生成与扩散](topics/generation.md) (28) · [高斯表示与泼溅](topics/gaussians.md) (38) · [未来预测与运动](topics/forecasting.md) (41) · [自监督与蒸馏](topics/supervision.md) (39) · [效率与稀疏方法](topics/efficiency.md) (79)

[2027](years/2027.md) (3) · [2026](years/2026.md) (144) · [2025](years/2025.md) (133) · [2024](years/2024.md) (94) · [2023](years/2023.md) (49)

每篇论文只计入一个主分类。专题根据标题关键词生成，同一篇论文可能出现在多个专题中。年份按会议或期刊的发表年份记录，包含下一届会议已提前公布的论文。

## 检索和导出

1. 打开[离线检索页](index.html)，点击 GitHub 右上角的 **Download raw file**，在浏览器中打开下载的 HTML 文件。
2. 输入论文名、仓库名或论文编号，也可以组合筛选研究方向、年份、会议或期刊、专题和资源状态。
3. 点击 **详情** 查看源码、权重入口与核查依据。点击 **导出 CSV** 保存当前筛选结果。

## 如何判断资源是否可用

| 清单标记 | 含义 |
|---|---|
| `source` | 查到了对应的方法实现。代码和权重可能适用不同的许可条款。 |
| `project-page` | 查到了项目展示页，尚未确认完整源码。 |
| `structure` | 已读取代表性模型文件并检查格式、参数目录或压缩包内容。 |
| `component-only` | 只核实了部分组件，完整运行还需要其他模型。 |
| `dataset-limited` | 已核实的权重只适用于特定数据集。 |
| `unconfirmed` | 本轮未找到充分证据，作者后续可能已发布。 |

文件可读不保证能跑通推理或复现论文指标。例如，[DynamicCity 的备用压缩包](https://github.com/3DTopia/DynamicCity/issues/9)只包含 CARLA 权重。使用 nuScenes 前请查看[作者的兼容性说明](https://github.com/3DTopia/DynamicCity/issues/12)。

## 补充与纠错

欢迎为[待补权重的论文](guides/follow-up.md)提供作者发布的模型链接，或报告失效链接、同名仓库误配和版本差异。提交时请附论文编号、上游链接和核查日期。

[核查方法](guides/evidence.md) · [数据来源与使用条件](SOURCES.md) · [贡献指南](CONTRIBUTING.md)
