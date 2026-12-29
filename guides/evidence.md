# Reading the evidence · 核查说明

[中文首页](../README.md) · [English](../README.en.md) · [Data](../data/papers.csv)

## 复现置信度怎么分

每篇论文只归入一档。点击下面的档位可查看会议和期刊论文。CSV 里对应的字段是 `resource_evidence`。

| 档位 | CSV 值 | 判定方法 |
|---|---|---|
| [🟢 高置信](strong.md) | `strong` | 已确认论文方法源码和具名代码许可证，且代表性任务权重通过文件检查。未记录仅适用于其他数据集或缺少组件等明确限制。 |
| [🟡 中置信](medium.md) | `source` | 已确认方法源码。许可未明确、权重仅见文件名、缺少组件、版本或适用范围待核等情况都归入此档。无需独立权重的方法也可能归入此档。 |
| [🔴 低置信](low.md) | `unconfirmed` | 未确认完整方法源码，包括目前仅见项目页、文档、数据、部分实现或发布预告的情况。 |

例如，[DynamicCity 的备用压缩包](https://github.com/3DTopia/DynamicCity/issues/9)可读，但只核实了 CARLA 权重。使用 nuScenes 前请查看[作者的兼容性说明](https://github.com/3DTopia/DynamicCity/issues/12)。这类论文同时出现在[文件核查清单](files.md)和中置信清单。

置信度反映公开资源的核查进度，不能用来评价论文价值。代码和权重许可要分开确认。做创新性查重时建议覆盖全部档位。

## What was checked

The initial pass matched publication titles, identifiers and authors to paper pages, field indexes, repositories and model listings. A second pass targeted 231 records in tracks A and B. It looked for source code for 128 papers without a confirmed match and tested file availability for 103 papers with model leads. The remaining records retain their initial evidence level.

| Group in the second pass | Papers | Method source found | Representative model file checked |
|---|---:|---:|---:|
| Existing model leads | 103 | 103 | 94 |
| Previously unconfirmed code, 2026 | 64 | 14 | 6 |
| Previously unconfirmed code, other years | 64 | 5 | 2 |

Of the 102 file checks, 100 have no known restriction of the two kinds below. DynamicCity is limited to the CARLA variant checked. SceneSense still needs a separate conditioning model. These figures count publications. SGE and LaGS share a repository and have distinct releases.

For each file check, a source file from a relevant repository revision was read and parsed as Python. This is a static test. It does not establish that all dependencies install, training finishes or inference succeeds. Runtime behavior, numerical performance, hardware cost, label mapping and benchmark comparability require separate experiments.

## File evidence

| Value in file_check | Evidence | Interpretation |
|---|---|---|
| publisher-sha256 | Entire file matches the upstream SHA-256 | Strongest identity check here |
| full-crc | All archive entries passed CRC validation | Integrity within that archive |
| full-legacy | Read all bytes and recorded the hash and legacy markers | No independent publisher digest confirmed |
| tensor-index | PyTorch archive contains tensor storage entries | Sampled header and archive directory |
| split-index | Two ordered parts checked | Header and final volume index inspected |
| tensor-offsets | Safetensors metadata and final byte offset agree with file length | Header and shape information |
| legacy-markers | Legacy checkpoint signature and storage markers | Format evidence only |
| archive-list | General ZIP lists likely model files | Inner checkpoints were not individually loaded |
| none | No file check established | May still have a published link |

The check is for a representative file. For multiple modules or stages, check all prerequisites. size_bytes refers to the sampled object, including a whole container or the first part of a split archive. A full SHA-256 is included only where calculated on all bytes. The published hash match and archive integrity checks have distinct meanings.

## Status fields

**resource_evidence** is a convenience filter for replication planning. strong means identified source, a named repository license, a representative task model with a successful file check and no specific component or dataset limitation recorded. source means an implementation is identified but one or more of these checks are missing. unconfirmed covers other cases, including partial implementations. This field has no bearing on research quality.

- **code_status** uses source for a matched implementation. Other values include partial, hardware, project-page, docs-data, announced, unavailable, on-request, third-party, version-unclear and unconfirmed. A project link can be useful even without source files.
- **weights_status** uses structure for checked artifacts. dataset-limited and component-only flag specific limitations despite readable files. filename, link and landing-page describe shallower evidence. other-model is usually a backbone, teacher or initialization. partial, version-unclear, announced, access-required, unavailable and unconfirmed require follow-up. n/a marks approaches that appear to need no separate learned checkpoint.
- **code_license** records a repository indication at review time. Check the precise terms at the linked revision. Model terms may differ from code terms.
- **entry** links a revision-specific file used during review. **source** provides optional supporting evidence, such as author documentation or a release discussion. **reviewed** is the check date. Empty fields mean no corresponding evidence was recorded.

## 中文摘要

二次核查覆盖 231 篇。原 103 篇有权重线索的论文中，94 篇通过文件检查。原先未检得代码的 128 篇中，19 篇找回方法实现，另有 1 个硬件工具库，8 篇通过文件检查。未检得表示本轮线索不够，不能推断作者从未公开。

文件证据按实际操作记录。publisher-sha256 对齐作者完整文件哈希，full-crc 检查整包，full-legacy 读取完整旧格式文件。其余主要采用分段读取，核对参数目录、张量偏移或压缩包内文件名。只读到一份权重仍可能缺少其他组件。代码与权重许可需分别核实。
