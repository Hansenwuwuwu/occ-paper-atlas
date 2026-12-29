# World models · 世界模型

[中文首页](../README.md) · [English](../README.en.md) · [Evidence guide](../guides/evidence.md) · [CSV](../data/papers.csv)

Title matches only. Topics can overlap and some relevant papers use other terms.

**18 papers** · 11 with an identified implementation · 7 with a file check

A file check covers one representative artifact. Check version and modality before use. Some model links initiate downloads.

## 2026 · 11

| Paper | Venue | Code or project | Model | File evidence |
|---|---|---|---|---|
| [SparseWorld: A Flexible, Adaptive, and Efficient 4D Occupancy World Model Powered by Sparse and Dynamic Queries](<https://ojs.aaai.org/index.php/AAAI/article/view/37347>)<br><sub>OCC-259</sub> | AAAI | [source](<https://github.com/MSunDYY/SparseWorld>) · [file](<https://github.com/MSunDYY/SparseWorld/blob/14f5fe3bdd3428002d913988fbfd9b653a1a207e/tools/test.py>) | [structure](<https://huggingface.co/MSunDYY2001/SparseWorld/blob/main/ckpts/epoch_56.pth>) | tensor-index |
| [GenieDrive: Towards Physics-Aware Driving World Model with 4D Occupancy Guided Video Generation](<https://openaccess.thecvf.com/content/CVPR2026/html/Yang_GenieDrive_Towards_Physics-Aware_Driving_World_Model_with_4D_Occupancy_Guided_CVPR_2026_paper.html>)<br><sub>OCC-274</sub> <sub>· genie_occ.pth sampled. The diffusion component also returned a model header.</sub> | CVPR | [source](<https://github.com/Huster-YZY/GenieDrive>) · [file](<https://github.com/Huster-YZY/GenieDrive/blob/da48a529ffbe14136688e9b7a56f5d1061c366c5/occ_gen/tools/test.py>) | [structure](<https://huggingface.co/ANIYA673/GenieDrive/blob/main/genie_occ.pth>) | full-crc |
| [SparseWorld-TC: Trajectory-Conditioned Sparse Occupancy World Model](<https://openaccess.thecvf.com/content/CVPR2026/html/Du_SparseWorld-TC_Trajectory-Conditioned_Sparse_Occupancy_World_Model_CVPR_2026_paper.html>)<br><sub>OCC-278</sub> <sub>· Small variant sw-tc-small.pth.</sub> | CVPR | [source](<https://github.com/MrPicklesGG/SparseWorld-TC>) · [file](<https://github.com/MrPicklesGG/SparseWorld-TC/blob/8ef331da491f0c2c317d3d6cf3e21a9c8a1576be/val.py>) | [structure](<https://huggingface.co/MrPicklesGG/SparseWorld-TC/blob/main/sw-tc-small.pth>) | [publisher-sha256](<https://huggingface.co/MrPicklesGG/SparseWorld-TC/tree/main>) |
| [Vision-Centric 4D Occupancy Forecasting and Planning Via Implicit Residual World Models](<https://ras.papercept.net/conferences/conferences/ICRA26/program/ICRA26_ContentListWeb_5.html#thi1i_308>)<br><sub>OCC-310</sub> <sub>· IR-WM fully decoupled variant with planning.</sub> | ICRA | [source](<https://github.com/APRIL-ZJU/IR-WM>) · [file](<https://github.com/APRIL-ZJU/IR-WM/blob/94dbbf44d6c22e50db4080e986b3675eadbb4497/tools/test.py>) | [structure](<https://huggingface.co/Jianbiao/IR-WM/blob/main/MMO_MSO_with_plan_fully_decoupled.pth>) | [tensor-index](<https://github.com/APRIL-ZJU/IR-WM/blob/ir-wm/DOCS/TRAIN_EVAL.MD>) |
| [Aligned Delta-Triplane Transformers as Occupancy World Models](<https://openreview.net/forum?id=TVtLbFPjtb>)<br><sub>OCC-322</sub> | NeurIPS | [source](<https://github.com/kyoran/ADTT>) | unconfirmed | — |
| [OccSora: 4D Occupancy Generation Models as World Simulators for Autonomous Driving](<https://doi.org/10.1109/tip.2026.3687468>)<br><sub>OCC-333</sub> | TIP | [source](<https://github.com/wzzheng/OccSora>) | unconfirmed | — |
| [TriO: Tri-Modal Unsupervised Occupancy World Model for Anything Perception](<https://eccv.ecva.net/virtual/2026/poster/4951>)<br><sub>OCC-289</sub> | ECCV | unconfirmed | unconfirmed | [source note](<https://arxiv.org/abs/2609.32013>) |
| [OccDriver: Future Occupancy Guided Dual-branch Trajectory Planner in Autonomous Driving](<https://openreview.net/forum?id=abJCjkIwi5>)<br><sub>OCC-299</sub> | ICLR | unconfirmed | unconfirmed | [source note](<https://proceedings.iclr.cc/paper_files/paper/2026/hash/e59bf9a9077c361ed57180fc79c5b8d8-Abstract-Conference.html>) |
| [OccLLaMA: A Unified Occupancy-Language-Action World Model for Enhancing Motion Planning Via Multi-Task Learning](<https://ras.papercept.net/conferences/conferences/ICRA26/program/ICRA26_ContentListWeb_5.html#thi2i_301>)<br><sub>OCC-307</sub> | ICRA | [project-page](<https://vilonge.github.io/OccLLaMA_Page/>) | unconfirmed | — |
| [OWMDrive: Causality-Aware End-to-End Autonomous Driving via 4D Occupancy World Model](<https://2026.ieee-iros.org/program/poster-sessions/#pn:1217>)<br><sub>OCC-316</sub> | IROS | unconfirmed | unconfirmed | [source note](<https://arxiv.org/abs/2606.30421>) |
| [ArtCore: Arbitrary Trajectory Conditioned Occupancy World Model for Reinforcement Learning Based Driving Optimization](<https://doi.org/10.1109/lra.2026.3759664>)<br><sub>OCC-328</sub> | RAL | unconfirmed | unconfirmed | [source note](<https://uav.hkust.edu.hk/publications/>) |

## 2025 · 6

| Paper | Venue | Code or project | Model | File evidence |
|---|---|---|---|---|
| [GaussianWorld: Gaussian World Model for Streaming 3D Occupancy Prediction](<https://openaccess.thecvf.com/content/CVPR2025/html/Zuo_GaussianWorld_Gaussian_World_Model_for_Streaming_3D_Occupancy_Prediction_CVPR_2025_paper.html>)<br><sub>OCC-268</sub> | CVPR | [source](<https://github.com/zuosc19/GaussianWorld>) · [file](<https://github.com/zuosc19/GaussianWorld/blob/b43629eaecffd5a7cbaac1a55517766e6263e4fc/eval.py>) | [structure](<https://cloud.tsinghua.edu.cn/f/4939dcc50b2a44c1b98d/>) | tensor-index |
| [Semi-Supervised Vision-Centric 3D Occupancy World Model for Autonomous Driving](<https://openreview.net/forum?id=rCX9l4OTCT>)<br><sub>OCC-298</sub> | ICLR | [source](<https://github.com/getterupper/PreWorld>) · [file](<https://github.com/getterupper/PreWorld/blob/0b0e0215263c63192fa928587ac9a79258b3fb36/tools/test.py>) | [structure](<https://huggingface.co/FortyTwoo/PreWorld/blob/main/preworld_nuscenes_3docc_stbase_pretrained.pth>) | tensor-index |
| [COME: Adding Scene-Centric Forecasting Control to Occupancy World Model](<https://openreview.net/forum?id=EYxLmZRSK1>)<br><sub>OCC-320</sub> <sub>· Three-second ControlNet. The world model file also returned a checkpoint header.</sub> | NeurIPS | [source](<https://github.com/synsin0/COME>) · [file](<https://github.com/synsin0/COME/blob/d88378b43e37ef17c108ff0213646db568d0879b/tools/test_diffusion_control.py>) | [structure](<https://huggingface.co/synsin0/come/blob/main/work_dir/dome_controlnet_3s/best_miou_controlnet.pth>) | tensor-index |
| [Driving in the Occupancy World: Vision-Centric 4D Occupancy Forecasting and Planning via World Models for Autonomous Driving](<https://ojs.aaai.org/index.php/AAAI/article/view/33010>)<br><sub>OCC-256</sub> | AAAI | [source](<https://github.com/yuyang-cloud/Drive-OccWorld>) | unconfirmed | — |
| [DIO: Decomposable Implicit 4D Occupancy-Flow World Model](<https://openaccess.thecvf.com/content/CVPR2025/html/Diehl_DIO_Decomposable_Implicit_4D_Occupancy-Flow_World_Model_CVPR_2025_paper.html>)<br><sub>OCC-267</sub> | CVPR | [project-page](<https://waabi.ai/research/dio>) | unconfirmed | — |
| [Gaussian-based World Model: Gaussian Priors for Voxel-Based Occupancy Prediction and Future Motion Prediction](<https://openaccess.thecvf.com/content/ICCV2025/html/Feng_Gaussian-based_World_Model_Gaussian_Priors_for_Voxel-Based_Occupancy_Prediction_and_ICCV_2025_paper.html>)<br><sub>OCC-292</sub> | ICCV | [docs-data](<https://github.com/FengZicai/GWM>) | unconfirmed | [source note](<https://openaccess.thecvf.com/content/ICCV2025/papers/Feng_Gaussian-based_World_Model_Gaussian_Priors_for_Voxel-Based_Occupancy_Prediction_and_ICCV_2025_paper.pdf>) |

## 2024 · 1

| Paper | Venue | Code or project | Model | File evidence |
|---|---|---|---|---|
| [OccWorld: Learning a 3D Occupancy World Model for Autonomous Driving](<https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/2024_ECCV_2024_paper.php>)<br><sub>OCC-284</sub> <sub>· Published share reports that the link no longer exists. Third-party mirrors excluded.</sub> | ECCV | [source](<https://github.com/wzzheng/OccWorld>) · [file](<https://github.com/wzzheng/OccWorld/blob/1ee7f77ecc4c984a4f7f6411d95c2e6e73806b6e/eval_metric_stp3.py>) | [unavailable](<https://cloud.tsinghua.edu.cn/d/ff4612b2453841fba7a5/>) | [source note](<https://github.com/wzzheng/OccWorld/issues/39>) |
