# OCC Paper Atlas

[中文](README.zh-CN.md) · [Browse model files](guides/files.md) · [Evidence guide](guides/evidence.md) · [CSV](data/papers.csv) · [Contribute](CONTRIBUTING.md)

Find 3D and 4D occupancy papers, their implementations, and the evidence behind individual checkpoint links. The index covers **{total} papers**, including **{sources} with source code identified** and **{verified} with a model file check**. Last review on {day}.

## Start with a task

{topics}

**By year**　{years}

**By title keywords**　{lenses}

The main tracks assign each paper one home. Keyword collections overlap. Publication years follow the venue, including early listings for the next conference year.

## Choosing a baseline

- [Start with {strong} entries with strong resource evidence](guides/strong.md) if you need an implementation, a named code license and a checked task artifact.
- [Browse checked artifacts](guides/files.md) to find representative model variants and the associated source files. Each row distinguishes archive inspection, parameter metadata, whole-file integrity, and publisher checksums.
- [Find missing weights](guides/follow-up.md) to help resolve inaccessible links or incomplete model releases.
- [Download the offline explorer](index.html) using **Download raw file**, open it in a browser, then filter by topic, year, venue and availability. Search includes project names. Results export to CSV.

A file check alone cannot establish that a model runs, reproduces a score or allows commercial use. For example, the [DynamicCity archive](https://github.com/3DTopia/DynamicCity/issues/9) contains CARLA checkpoints. Check [nuScenes compatibility](https://github.com/3DTopia/DynamicCity/issues/12) before choosing it for that dataset.

## Methods and updates

[How the checks work](guides/evidence.md) · [Provenance and reuse](SOURCES.md) · [How to send a correction](CONTRIBUTING.md)

The repository contains a bibliographic index and links. Authors and publishers host the papers, source code, datasets and weights. Suggested citation when referencing an entry is its paper ID, publication link, review date and the relevant upstream release.
