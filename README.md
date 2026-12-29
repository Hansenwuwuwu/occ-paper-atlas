# OCC Paper Atlas

[中文](README.zh-CN.md) · [Browse model files](guides/files.md) · [Evidence guide](guides/evidence.md) · [CSV](data/papers.csv) · [Contribute](CONTRIBUTING.md)

Find 3D and 4D occupancy papers, their implementations, and the evidence behind individual checkpoint links. The index covers **423 papers**, including **208 with source code identified** and **102 with a model file check**. Last review on 2026-12-29.

## Start with a task

| Track | Papers | Source identified | File checked |
|---|---:|---:|---:|
| [A · 3D occupancy and semantic scene completion](topics/3d-occupancy.md) | 254 | 136 | 71 |
| [B · 4D occupancy, forecasting and generation](topics/4d-world-models.md) | 86 | 49 | 31 |
| [C · Robotic mapping and navigation](topics/robot-mapping.md) | 53 | 13 | 0 |
| [D · Implicit occupancy fields and shape](topics/implicit-fields.md) | 10 | 4 | 0 |
| [E · Downstream tasks using occupancy](topics/downstream.md) | 20 | 6 | 0 |

**By year**　[2027](years/2027.md) (3) · [2026](years/2026.md) (144) · [2025](years/2025.md) (133) · [2024](years/2024.md) (94) · [2023](years/2023.md) (49)

**By title keywords**　[World models](topics/world-models.md) (18) · [Panoptic, instance and tracking](topics/panoptic.md) (16) · [Open vocabulary and language](topics/open-vocabulary.md) (26) · [Generation and diffusion](topics/generation.md) (28) · [Gaussian representations and splatting](topics/gaussians.md) (38) · [Forecasting and motion](topics/forecasting.md) (41) · [Self-supervision and distillation](topics/supervision.md) (39) · [Efficiency and sparse models](topics/efficiency.md) (79)

The main tracks assign each paper one home. Keyword collections overlap. Publication years follow the venue, including early listings for the next conference year.

## Choosing a baseline

- [Start with 61 entries with strong resource evidence](guides/strong.md) if you need an implementation, a named code license and a checked task artifact.
- [Browse checked artifacts](guides/files.md) to find representative model variants and the associated source files. Each row distinguishes archive inspection, parameter metadata, whole-file integrity, and publisher checksums.
- [Find missing weights](guides/follow-up.md) to help resolve inaccessible links or incomplete model releases.
- [Download the offline explorer](index.html) using **Download raw file**, open it in a browser, then filter by topic, year, venue and availability. Search includes project names. Results export to CSV.

A file check alone cannot establish that a model runs, reproduces a score or allows commercial use. For example, the [DynamicCity archive](https://github.com/3DTopia/DynamicCity/issues/9) contains CARLA checkpoints. Check [nuScenes compatibility](https://github.com/3DTopia/DynamicCity/issues/12) before choosing it for that dataset.

## Methods and updates

[How the checks work](guides/evidence.md) · [Provenance and reuse](SOURCES.md) · [How to send a correction](CONTRIBUTING.md)

The repository contains a bibliographic index and links. Authors and publishers host the papers, source code, datasets and weights. Suggested citation when referencing an entry is its paper ID, publication link, review date and the relevant upstream release.
