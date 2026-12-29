# Contributing · 补充和纠错

[中文首页](README.md) · [English](README.en.md) · [Field definitions](guides/evidence.md)

A useful correction includes the paper ID, the original paper, the author-maintained link, and the date it was checked. Mention the dataset, modality and model stage if there are several variants.

1. Edit only the affected records in [data/papers.csv](data/papers.csv). Keep existing IDs. For a new entry use the next unused ID and verify that the publication URL is unique. Never add private links, access codes, personal paths or model files.
2. Set each status to the strongest evidence you can substantiate. Use none in file_check for an untested link. A shared architecture, data download or example command alone cannot confirm a paper checkpoint.
3. Run the following from the repository root with Python 3.10 or newer. The builder and validation checks require only the standard library and run offline.

~~~sh
python3 scripts/build.py
python3 scripts/build.py --check
~~~

4. Include the regenerated views with the CSV change. Check the Chinese and English homepages and the offline explorer. The builder keeps README.zh-CN.md synchronized with README.md for existing links. Keep dated evidence summaries clearly distinguished from newly added records.

提交更正时请附上编号、论文链接、作者仓库、核查日期，以及权重对应的数据集和版本。只修改 CSV 中有证据的字段，再运行上面的两条命令。不要提交模型本体、验证码、私人路径或带授权信息的链接。
