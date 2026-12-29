# OCC 顶会顶刊论文清单

**OCC Paper Atlas** 收录 {period} 年发表或已提前公布的 **{total} 篇 OCC 论文**，涵盖 3D 占据感知（Occupancy）、语义场景补全、4D 预测与世界模型、机器人建图等方向。

[会议论文 · {conferences} 篇](venues/conferences.md)　|　[期刊论文 · {journals} 篇](venues/journals.md)　|　[离线筛选](index.html)　|　[完整 CSV](data/papers.csv)　|　[English](README.en.md)

## 按复现置信度选论文

点击档位查看完整清单，点击数字跳到该档的会议或期刊论文。

{confidence}

分档仅反映代码和权重的公开情况与核查程度。**高置信不保证能复现论文指标，低置信也不代表论文质量低。**

## 按会议和期刊查找

{venues}

会议与期刊重复收录的论文只计一次。年份按会议届次或期刊发表年份统计。[收录范围与数据来源](SOURCES.md)

## 按研究方向查找

每篇论文归入一个主方向。点击方向查看全部论文，点击数字直接查看该方向对应的置信度分组。

{topics}

**按年份**　{years}

**按专题**　{lenses}

专题按标题关键词匹配，可以重叠。

## 复现前先看什么

- **选基线**　先看[高置信清单](guides/strong.md)中的代码、许可证和权重，核对数据集、传感器配置与模型版本。
- **查权重**　{sources} 篇已找到方法实现，其中 [{verified} 篇检查过代表性模型文件](guides/files.md)。这 {verified} 篇中有 {strong_files} 篇高置信、{medium_files} 篇中置信。即使权重可读，也可能缺少许可信息或配套组件。
- **组合筛选**　在[离线检索页](index.html)点击 **Download raw file**，用浏览器打开下载的 HTML，按置信度、年份、会议或期刊、方向组合筛选，再导出 CSV。

最近一次资源核查为 **{day}**。欢迎在补充时附上论文编号、作者链接和核查日期。

[分档与核查方法](guides/evidence.md) · [待补权重](guides/follow-up.md) · [补充与纠错](CONTRIBUTING.md)
