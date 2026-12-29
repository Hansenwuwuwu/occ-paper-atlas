# OCC 顶会顶刊论文清单

**OCC Paper Atlas** 收录 2023–2027 年发表或已提前公布的 **423 篇 OCC 论文**，涵盖 3D 占据感知（Occupancy）、语义场景补全、4D 预测与世界模型、机器人建图等方向。

[会议论文 · 300 篇](venues/conferences.md)　|　[期刊论文 · 123 篇](venues/journals.md)　|　[离线筛选](index.html)　|　[完整 CSV](data/papers.csv)　|　[English](README.en.md)

## 按复现置信度选论文

点击档位查看完整清单，点击数字跳到该档的会议或期刊论文。

| 复现置信度 | 会议 | 期刊 | 分档依据 |
|---|---:|---:|---|
| 🟢 **[高置信 · 61 篇](guides/strong.md)** | [55](guides/strong.md#会议论文) | [6](guides/strong.md#期刊论文) | 有源码和明确的代码许可，已检查对应权重文件。 |
| 🟡 **[中置信 · 147 篇](guides/medium.md)** | [112](guides/medium.md#会议论文) | [35](guides/medium.md#期刊论文) | 有源码，许可、权重、版本或配套组件仍需核对。 |
| 🔴 **[低置信 · 215 篇](guides/low.md)** | [133](guides/low.md#会议论文) | [82](guides/low.md#期刊论文) | 完整实现待核实，可能只找到项目页或部分代码。 |

分档仅反映代码和权重的公开情况与核查程度。**高置信不保证能复现论文指标，低置信也不代表论文质量低。**

## 按会议和期刊查找

**会议论文**　[CVPR 67](venues/conferences.md#cvpr) · [ICCV 34](venues/conferences.md#iccv) · [ECCV 27](venues/conferences.md#eccv) · [NeurIPS 21](venues/conferences.md#neurips) · [ICRA 46](venues/conferences.md#icra) · [IROS 42](venues/conferences.md#iros) · **[全部会议 →](venues/conferences.md)**

**期刊论文**　[TPAMI 6](venues/journals.md#tpami) · [IJCV 4](venues/journals.md#ijcv) · [TIP 7](venues/journals.md#tip) · [TCSVT 17](venues/journals.md#tcsvt) · [T-RO 7](venues/journals.md#t-ro) · [RA-L 31](venues/journals.md#ra-l) · **[全部期刊 →](venues/journals.md)**

会议与期刊重复收录的论文只计一次。年份按会议届次或期刊发表年份统计。[收录范围与数据来源](SOURCES.md)

## 按研究方向查找

每篇论文归入一个主方向。点击方向查看全部论文，点击数字直接查看该方向对应的置信度分组。

| 主方向 | 总数 | 🟢 高 | 🟡 中 | 🔴 低 |
|---|---:|---:|---:|---:|
| [A · 三维占据与语义场景补全](topics/3d-occupancy.md) | 254 | [41](topics/3d-occupancy.md#高置信) | [95](topics/3d-occupancy.md#中置信) | [118](topics/3d-occupancy.md#低置信) |
| [B · 四维占据、预测与生成](topics/4d-world-models.md) | 86 | [20](topics/4d-world-models.md#高置信) | [29](topics/4d-world-models.md#中置信) | [37](topics/4d-world-models.md#低置信) |
| [C · 机器人建图与导航](topics/robot-mapping.md) | 53 | 0 | [13](topics/robot-mapping.md#中置信) | [40](topics/robot-mapping.md#低置信) |
| [D · 隐式占据场与形状](topics/implicit-fields.md) | 10 | 0 | [4](topics/implicit-fields.md#中置信) | [6](topics/implicit-fields.md#低置信) |
| [E · 占据表示的下游应用](topics/downstream.md) | 20 | 0 | [6](topics/downstream.md#中置信) | [14](topics/downstream.md#低置信) |

**按年份**　[2027 (3)](years/2027.md) · [2026 (144)](years/2026.md) · [2025 (133)](years/2025.md) · [2024 (94)](years/2024.md) · [2023 (49)](years/2023.md)

**按专题**　[世界模型 (18)](topics/world-models.md) · [全景、实例与跟踪 (16)](topics/panoptic.md) · [开放词汇与语言 (26)](topics/open-vocabulary.md) · [生成与扩散 (28)](topics/generation.md) · [高斯表示与泼溅 (38)](topics/gaussians.md) · [未来预测与运动 (41)](topics/forecasting.md) · [自监督与蒸馏 (39)](topics/supervision.md) · [效率与稀疏方法 (79)](topics/efficiency.md)

专题按标题关键词匹配，可以重叠。

## 复现前先看什么

- **选基线**　先看[高置信清单](guides/strong.md)中的代码、许可证和权重，核对数据集、传感器配置与模型版本。
- **查权重**　208 篇已找到方法实现，其中 [102 篇检查过代表性模型文件](guides/files.md)。这 102 篇中有 61 篇高置信、41 篇中置信。即使权重可读，也可能缺少许可信息或配套组件。
- **组合筛选**　在[离线检索页](index.html)点击 **Download raw file**，用浏览器打开下载的 HTML，按置信度、年份、会议或期刊、方向组合筛选，再导出 CSV。

最近一次资源核查为 **2026-12-29**。欢迎在补充时附上论文编号、作者链接和核查日期。

[分档与核查方法](guides/evidence.md) · [待补权重](guides/follow-up.md) · [补充与纠错](CONTRIBUTING.md)
