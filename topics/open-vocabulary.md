# Open vocabulary and language · 开放词汇与语言

[中文首页](../README.md) · [English](../README.en.md) · [Evidence guide](../guides/evidence.md) · [CSV](../data/papers.csv)

Title matches only. Topics can overlap and some relevant papers use other terms.

**26 papers** · 16 with an identified implementation · 8 with a file check

A file check covers one representative artifact. Check version and modality before use. Some model links initiate downloads.

## 2026 · 8

| Paper | Venue | Code or project | Model | File evidence |
|---|---|---|---|---|
| [Monocular Open Vocabulary Occupancy Prediction for Indoor Scenes](<https://openaccess.thecvf.com/content/CVPR2026/html/Zhou_Monocular_Open_Vocabulary_Occupancy_Prediction_for_Indoor_Scenes_CVPR_2026_paper.html>)<br><sub>OCC-062</sub> | CVPR | [source](<https://github.com/JuIvyy/LegoOcc>) · [file](<https://github.com/JuIvyy/LegoOcc/blob/46f4fa7e880513d61a75afddf8e3e1dba223540d/demo/demo.py>) | [structure](<https://huggingface.co/JuIvyy/LegoOcc/blob/main/model.safetensors>) | tensor-offsets |
| [Geometry-Aware Spatio-Temporal Context Modeling for 4D Occupancy Forecasting](<https://eccv.ecva.net/virtual/2026/poster/5843>)<br><sub>OCC-286</sub> | ECCV | [source](<https://github.com/chenst27/GAST>) · [file](<https://github.com/chenst27/GAST/blob/c4687255132e580468e1007168c57b00ce36b76a/tasks/occ3d_nuscenes/eval.py>) | [structure](<https://drive.google.com/file/d/1S-aqLxJqTt7Zhe9u_7xpf4QMbCgkcPR1/view>) | full-crc |
| [Progressive Gaussian Transformer with Anisotropy-aware Sampling for Open Vocabulary Occupancy Prediction](<https://openreview.net/forum?id=mHFaflQv93>)<br><sub>OCC-116</sub> | ICLR | [source](<https://github.com/yanchi-3dv/PG-Occ>) · [file](<https://github.com/yanchi-3dv/PG-Occ/blob/15f6db534bb62fcf67147f02fba319d13be114c7/val.py>) | [structure](<https://github.com/yanchi-3dv/PG-Occ/releases/download/v1.0/pg_occ_maskclip_8_miou15.15.pth>) | tensor-index |
| [OccDirector: Language-Guided Behavior and Interaction Generation in 4D Occupancy Space](<https://eccv.ecva.net/virtual/2026/poster/4768>)<br><sub>OCC-287</sub> | ECCV | [source](<https://github.com/lensfa-lzd/OccDirector>) | unconfirmed | — |
| [TIA-SSC: Text-Image Cross-Modal Alignment for Semantic Scene Completion](<https://doi.org/10.1007/s11263-026-02894-0>)<br><sub>OCC-142</sub> <sub>· External language model available. Task weights unconfirmed.</sub> | IJCV | [source](<https://github.com/Hibiki-Ula/TIASSC>) · [file](<https://github.com/Hibiki-Ula/TIASSC/blob/2a17c6ce6bcdd823cbc3c44e6e74a82518b2e80a/eval_ssc.py>) | other-model | — |
| [Temporal and spatial context aware voxel transformer for semantic scene completion](<https://doi.org/10.1016/j.neunet.2026.108754>)<br><sub>OCC-319</sub> | NN | [source](<https://github.com/djzgroup/SSC>) · [file](<https://github.com/djzgroup/SSC/blob/a3b1554cce9e7f20b5920eab87ee138a6afa077e/main.py>) | unconfirmed | [source note](<https://www.sciencedirect.com/science/article/pii/S0893608026002169>) |
| [OccLLaMA: A Unified Occupancy-Language-Action World Model for Enhancing Motion Planning Via Multi-Task Learning](<https://ras.papercept.net/conferences/conferences/ICRA26/program/ICRA26_ContentListWeb_5.html#thi2i_301>)<br><sub>OCC-307</sub> | ICRA | [project-page](<https://vilonge.github.io/OccLLaMA_Page/>) | unconfirmed | — |
| [Hierarchical Context Alignment With Disentangled Geometric and Temporal Modeling for Semantic Occupancy Prediction](<https://doi.org/10.1109/tpami.2025.3650478>)<br><sub>OCC-337</sub> <sub>· The original and extended versions share a repository. Separate checkpoint unconfirmed.</sub> | TPAMI | [version-unclear](<https://github.com/Arlo0o/HTCL>) · [file](<https://github.com/Arlo0o/HTCL/blob/9cb74a9af75e88c5370fc66265a6e25f223979ba/tools/train.py>) | version-unclear | [source note](<https://arxiv.org/abs/2412.08243>) |

## 2025 · 12

| Paper | Venue | Code or project | Model | File evidence |
|---|---|---|---|---|
| [AGO: Adaptive Grounding for Open World 3D Occupancy Prediction](<https://openaccess.thecvf.com/content/ICCV2025/html/Li_AGO_Adaptive_Grounding_for_Open_World_3D_Occupancy_Prediction_ICCV_2025_paper.html>)<br><sub>OCC-097</sub> | ICCV | [source](<https://github.com/EdwardLeeLPZ/AGO>) · [file](<https://github.com/EdwardLeeLPZ/AGO/blob/6bcc301b7d726876c5035c95b955790ee747621b/tools/test.py>) | [structure](<https://huggingface.co/EdwardLeeLPZ/AGO/blob/main/ago_nuscenes_self_supervised.pth>) | tensor-index |
| [IPFormer: Visual 3D Panoptic Scene Completion with Context-Adaptive Instance Proposals](<https://openreview.net/forum?id=Y0hymKkn2a>)<br><sub>OCC-172</sub> <sub>· Two parts sampled. The last part contains a tensor index. Size refers to the first part.</sub> | NeurIPS | [source](<https://github.com/markus-42/IPFormer>) · [file](<https://github.com/markus-42/IPFormer/blob/247e2302f1da0b332b0f8651d1f525f6380bfb0a/inference_to_pkl.py>) | [structure](<https://github.com/markus-42/IPFormer/releases/tag/v1.0.0>) | split-index |
| [LangOcc: Open Vocabulary Occupancy Estimation via Volume Rendering](<https://openreview.net/forum?id=KhjlXNbYea>)<br><sub>OCC-003</sub> | 3DV | [source](<https://github.com/boschresearch/LangOcc>) | other-model | — |
| [VLScene: Vision-Language Guidance Distillation for Camera-Based 3D Semantic Scene Completion](<https://ojs.aaai.org/index.php/AAAI/article/view/32841>)<br><sub>OCC-018</sub> | AAAI | [source](<https://github.com/willemeng/VLScene>) · [file](<https://github.com/willemeng/VLScene/blob/11fe2374aef1de19b951579dabe475fd216eaa0f/tools/test.py>) | access-required | — |
| [Language Driven Occupancy Prediction](<https://openaccess.thecvf.com/content/ICCV2025/html/Yu_Language_Driven_Occupancy_Prediction_ICCV_2025_paper.html>)<br><sub>OCC-107</sub> | ICCV | [source](<https://github.com/pkqbajng/LOcc>) | [unconfirmed](<https://github.com/pkqbajng/LOcc/releases>) | — |
| [Occ-LLM: Enhancing Autonomous Driving with Occupancy-Based Large Language Models](<https://doi.org/10.1109/ICRA55743.2025.11127665>)<br><sub>OCC-131</sub> | ICRA | [source](<https://github.com/Tianshuo-Xu/Occ-LLM>) | unconfirmed | — |
| [LOMA: Language-assisted Semantic Occupancy Network via Triplane Mamba](<https://ojs.aaai.org/index.php/AAAI/article/view/32264>)<br><sub>OCC-012</sub> | AAAI | announced | unconfirmed | — |
| [AutoOcc: Automatic Open-Ended Semantic Occupancy Annotation via Vision-Language Guided Gaussian Splatting](<https://openaccess.thecvf.com/content/ICCV2025/html/Zhou_AutoOcc_Automatic_Open-Ended_Semantic_Occupancy_Annotation_via_Vision-Language_Guided_Gaussian_ICCV_2025_paper.html>)<br><sub>OCC-099</sub> | ICCV | [docs-data](<https://github.com/VDIGPKU/AutoOcc>) | unconfirmed | — |
| [FutureNet-LoF: Joint Trajectory Prediction and Lane Occupancy Field Prediction with Future Context Encoding](<https://doi.org/10.1109/ICRA55743.2025.11128073>)<br><sub>OCC-415</sub> | ICRA | unconfirmed | unconfirmed | — |
| [CLIP prior-guided 3D open-vocabulary occupancy prediction](<https://doi.org/10.1016/j.patcog.2025.111347>)<br><sub>OCC-181</sub> | PR | unconfirmed | unconfirmed | [source note](<https://www.sciencedirect.com/science/article/pii/S003132032500007X>) |
| [SceneComplete: Open-World 3D Scene Completion in Cluttered Real World Environments for Robot Manipulation](<https://doi.org/10.1109/lra.2025.3630884>)<br><sub>OCC-375</sub> | RAL | [project-page](<https://scenecomplete.github.io>) | unconfirmed | — |
| [Augmented Hierarchical Scene Prior Learning With Context-Based Scene Completion Network for Visual Semantic Navigation](<https://doi.org/10.1109/tcds.2025.3597151>)<br><sub>OCC-380</sub> | TCDS | unconfirmed | unconfirmed | — |

## 2024 · 5

| Paper | Venue | Code or project | Model | File evidence |
|---|---|---|---|---|
| [Hierarchical Temporal Context Learning for Camera-based Semantic Scene Completion](<https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/502_ECCV_2024_paper.php>)<br><sub>OCC-282</sub> | ECCV | [source](<https://github.com/Arlo0o/HTCL>) · [file](<https://github.com/Arlo0o/HTCL/blob/9cb74a9af75e88c5370fc66265a6e25f223979ba/tools/test.py>) | [structure](<https://drive.google.com/file/d/1e6QWM__dhN5Bvme76MErkwJtD_UHQH06/view>) | tensor-index |
| [Context and Geometry Aware Voxel Transformer for Semantic Scene Completion](<https://openreview.net/forum?id=9bu627mTfs>)<br><sub>OCC-165</sub> | NeurIPS | [source](<https://github.com/pkqbajng/CGFormer>) · [file](<https://github.com/pkqbajng/CGFormer/blob/0331e119480c97da815c93768cf0d12df9ae5be7/main.py>) | [structure](<https://github.com/pkqbajng/CGFormer/releases/download/v1.0/CGFormer-Efficient-Swin-SemanticKITTI.ckpt>) | tensor-index |
| [OpenOcc: Open Vocabulary 3D Scene Reconstruction via Occupancy Representation](<https://doi.org/10.1109/IROS58592.2024.10801860>)<br><sub>OCC-147</sub> | IROS | [source](<https://github.com/LogosIntelligenceLab/OpenOcc>) | unconfirmed | — |
| [VEON: Vocabulary-Enhanced Occupancy Prediction](<https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/7051_ECCV_2024_paper.php>)<br><sub>OCC-078</sub> | ECCV | unconfirmed | unconfirmed | — |
| [Zero-Shot Multi-Object Scene Completion](<https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/324_ECCV_2024_paper.php>)<br><sub>OCC-079</sub> | ECCV | [project-page](<https://sh8.io/#/oct_mae>) | unconfirmed | — |

## 2023 · 1

| Paper | Venue | Code or project | Model | File evidence |
|---|---|---|---|---|
| [POP-3D: Open-Vocabulary 3D Occupancy Prediction from Images](<https://openreview.net/forum?id=eBXM62SqKY>)<br><sub>OCC-164</sub> | NeurIPS | [source](<https://github.com/vobecant/POP3D>) · [file](<https://github.com/vobecant/POP3D/blob/032ec26d4ed09e260f7fe14e19baa987cdbc70cd/eval.py>) | [structure](<https://data.ciirc.cvut.cz/public/projects/2023POP3D/pop3d_weights.pth>) | tensor-index |
