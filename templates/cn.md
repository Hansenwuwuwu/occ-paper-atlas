# OCC Paper Atlas · 三维与四维占据论文索引

[English](README.en.md) · [高置信资源](guides/strong.md) · [权重核查记录](guides/files.md) · [离线检索](index.html) · [完整 CSV](data/papers.csv)

收录 **{total} 篇**占据感知、场景补全与世界模型相关论文。其中 **{sources} 篇**查到公开实现，**{verified} 篇**至少核查过一个模型文件。最近一次资源核查为 {day}。

**想找实验基线？** 从[这 {strong} 篇论文](guides/strong.md)开始。每篇都查到了方法实现、可识别的代码许可证和对应的模型文件。选用前，请核对传感器配置、数据集版本和权重许可。

## 按研究方向浏览

{topics}

## 按专题和年份浏览

{lenses}

{years}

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
