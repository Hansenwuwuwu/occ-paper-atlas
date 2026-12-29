# Panoptic, instance and tracking · 全景、实例与跟踪

[中文首页](../README.md) · [English](../README.en.md) · [Evidence guide](../guides/evidence.md) · [CSV](../data/papers.csv)

Title matches only. Topics can overlap and some relevant papers use other terms.

**16 papers** · 12 with an identified implementation · 10 with a file check

A file check covers one representative artifact. Check version and modality before use. Some model links initiate downloads.

## 2026 · 6

| Paper | Venue | Code or project | Model | File evidence |
|---|---|---|---|---|
| [Vision-Based Panoptic Occupancy Prediction in Urban Environments](<https://ras.papercept.net/conferences/conferences/ICRA26/program/ICRA26_ContentListWeb_3.html#tui1i_77>)<br><sub>OCC-309</sub> <sub>· Task checkpoint sfm_pan_occ.pth.</sub> | ICRA | [source](<https://github.com/PRBonn/SfmPanOcc>) · [file](<https://github.com/PRBonn/SfmPanOcc/blob/d63e86c5bab926a2bacb36841b06cca86a1bb342/tools/test.py>) | [structure](<https://www.ipb.uni-bonn.de/html/projects/sfmpanocc2025/sfm_pan_occ.pth>) | [tensor-index](<https://github.com/PRBonn/SfmPanOcc/blob/main/docs/prepare_data.md>) |
| [OccTrack360: 4D Panoptic Occupancy Tracking from Surround-View Fisheye Cameras](<https://2026.ieee-iros.org/program/poster-sessions/#pn:1298>)<br><sub>OCC-317</sub> | IROS | [source](<https://github.com/YouthZest-Lin/OccTrack360>) · [file](<https://github.com/YouthZest-Lin/OccTrack360/blob/f5943b4cf8770b7fc873c544d47d64d24f91d108/test.py>) | [structure](<https://huggingface.co/YouthZestLin/OccTrack360/blob/main/FoSOcc_perspective_ema.pth>) | tensor-index |
| [Streaming Gaussian Encoding for 4D Panoptic Occupancy Tracking](<https://2026.ieee-iros.org/program/poster-sessions/#pn:2962>)<br><sub>OCC-318</sub> <sub>· SGE release. Shared repository with LaGS. Check the noncommercial weight terms.</sub> | IROS | [source](<https://github.com/robot-learning-freiburg/LaGS>) · [file](<https://github.com/robot-learning-freiburg/LaGS/blob/8ab314935b444ca7b23bb709f3be3e5c02899d5e/scripts/evals/eval_occupancy.py>) | [structure](<https://github.com/robot-learning-freiburg/LaGS/releases/download/sge/v1.0/sge-r50-nusc-f1p7.ckpt>) | tensor-index |
| [Latent Gaussian Splatting for 4D Panoptic Occupancy Tracking](<https://doi.org/10.1109/lra.2026.3703990>)<br><sub>OCC-330</sub> <sub>· LaGS release. Shared repository with SGE. Check the noncommercial weight terms.</sub> | RAL | [source](<https://github.com/robot-learning-freiburg/LaGS>) · [file](<https://github.com/robot-learning-freiburg/LaGS/blob/8ab314935b444ca7b23bb709f3be3e5c02899d5e/scripts/evals/eval_occupancy.py>) | [structure](<https://github.com/robot-learning-freiburg/LaGS/releases/download/lags/v1.0/lags_2s-r50-nusc-f1.ckpt>) | tensor-index |
| [An Instance-Centric Panoptic Occupancy Prediction Benchmark for Autonomous Driving](<https://openaccess.thecvf.com/content/CVPR2026/html/Feng_An_Instance-Centric_Panoptic_Occupancy_Prediction_Benchmark_for_Autonomous_Driving_CVPR_2026_paper.html>)<br><sub>OCC-273</sub> | CVPR | [partial](<https://github.com/fengyi233/carlaocc>) | unconfirmed | — |
| [TTCAD: Guided 3D Instance-Level Scene Completion via 2D Outpainting at Test-Time](<https://doi.org/10.1109/tmm.2026.3724352>)<br><sub>OCC-244</sub> | TMM | unconfirmed | unconfirmed | [source note](<https://portal.fis.tum.de/en/publications/ttcad-guided-3d-instance-level-scene-completion-via-2d-outpaintin/>) |

## 2025 · 5

| Paper | Venue | Code or project | Model | File evidence |
|---|---|---|---|---|
| [Disentangling Instance and Scene Contexts for 3D Semantic Scene Completion](<https://openaccess.thecvf.com/content/ICCV2025/html/Liu_Disentangling_Instance_and_Scene_Contexts_for_3D_Semantic_Scene_Completion_ICCV_2025_paper.html>)<br><sub>OCC-100</sub> | ICCV | [source](<https://github.com/Enyu-Liu/DISC>) · [file](<https://github.com/Enyu-Liu/DISC/blob/00ecc7fc592e07558b9f5516b4c9fbada6892b4e/tools/test.py>) | [structure](<https://github.com/Enyu-Liu/DISC/releases/download/v1.0.0/DISC_SemanticKitti.ckpt>) | tensor-index |
| [TrackOcc: Camera-Based 4D Panoptic Occupancy Tracking](<https://doi.org/10.1109/ICRA55743.2025.11128437>)<br><sub>OCC-305</sub> | ICRA | [source](<https://github.com/Tsinghua-MARS-Lab/TrackOcc>) · [file](<https://github.com/Tsinghua-MARS-Lab/TrackOcc/blob/f088cefd9b5ec6565323218eaf146cb48dee3f84/test.py>) | [structure](<https://huggingface.co/zgchen33/TrackOcc/blob/main/trackocc_r50_704x256_3inst_3f_8gpu.pth>) | tensor-index |
| [IPFormer: Visual 3D Panoptic Scene Completion with Context-Adaptive Instance Proposals](<https://openreview.net/forum?id=Y0hymKkn2a>)<br><sub>OCC-172</sub> <sub>· Two parts sampled. The last part contains a tensor index. Size refers to the first part.</sub> | NeurIPS | [source](<https://github.com/markus-42/IPFormer>) · [file](<https://github.com/markus-42/IPFormer/blob/247e2302f1da0b332b0f8651d1f525f6380bfb0a/inference_to_pkl.py>) | [structure](<https://github.com/markus-42/IPFormer/releases/tag/v1.0.0>) | split-index |
| [Particle-Based Instance-Aware Semantic Occupancy Mapping in Dynamic Environments](<https://doi.org/10.1109/tro.2025.3526084>)<br><sub>OCC-392</sub> | TRO | [source](<https://github.com/tud-amr/semantic_dsp_map>) | unconfirmed | — |
| [LEGO-Motion: Learning-Enhanced Grids with Occupancy Instance Modeling for Class-Agnostic Motion Prediction](<https://ras.papercept.net/conferences/conferences/IROS25/program/IROS25_ContentListWeb_2.html#wedt24_04>)<br><sub>OCC-417</sub> | IROS | unconfirmed | unconfirmed | — |

## 2024 · 4

| Paper | Venue | Code or project | Model | File evidence |
|---|---|---|---|---|
| [PaSCo: Urban 3D Panoptic Scene Completion with Uncertainty Awareness](<https://openaccess.thecvf.com/content/CVPR2024/html/Cao_PaSCo_Urban_3D_Panoptic_Scene_Completion_with_Uncertainty_Awareness_CVPR_2024_paper.html>)<br><sub>OCC-041</sub> | CVPR | [source](<https://github.com/astra-vision/PaSCo>) · [file](<https://github.com/astra-vision/PaSCo/blob/eeff6d50cfbcc1b6c2ebffcd71a52460ce71f7a7/scripts/eval.py>) | [structure](<https://github.com/astra-vision/PaSCo/releases/download/v0.1.0/pasco.ckpt>) | tensor-index |
| [PanoOcc: Unified Occupancy Representation for Camera-based 3D Panoptic Segmentation](<https://openaccess.thecvf.com/content/CVPR2024/html/Wang_PanoOcc_Unified_Occupancy_Representation_for_Camera-based_3D_Panoptic_Segmentation_CVPR_2024_paper.html>)<br><sub>OCC-042</sub> | CVPR | [source](<https://github.com/Robertwyq/PanoOcc>) · [file](<https://github.com/Robertwyq/PanoOcc/blob/3d93b119fcced35612af05587b395e8b38d8271f/tools/test.py>) | [structure](<https://drive.google.com/file/d/15OwW4og6k8vSAWSYpG9Jquuk32u_tqdh/view>) | tensor-index |
| [Symphonize 3D Semantic Scene Completion with Contextual Instance Queries](<https://openaccess.thecvf.com/content/CVPR2024/html/Jiang_Symphonize_3D_Semantic_Scene_Completion_with_Contextual_Instance_Queries_CVPR_2024_paper.html>)<br><sub>OCC-045</sub> | CVPR | [source](<https://github.com/hustvl/Symphonies>) · [file](<https://github.com/hustvl/Symphonies/blob/4ca4ff25256b500826118ed26b027883be26a6e7/tools/test.py>) | [structure](<https://github.com/hustvl/Symphonies/releases/download/v1.0/semantic_kitti_e25_miou0.1489.ckpt>) | tensor-index |
| [Instance-Aware Monocular 3D Semantic Scene Completion](<https://doi.org/10.1109/tits.2023.3344806>)<br><sub>OCC-224</sub> | TITS | unconfirmed | unconfirmed | — |

## 2023 · 1

| Paper | Venue | Code or project | Model | File evidence |
|---|---|---|---|---|
| [BUOL: A Bottom-Up Framework With Occupancy-Aware Lifting for Panoptic 3D Scene Reconstruction From a Single Image](<https://openaccess.thecvf.com/content/CVPR2023/html/Chu_BUOL_A_Bottom-Up_Framework_With_Occupancy-Aware_Lifting_for_Panoptic_3D_CVPR_2023_paper.html>)<br><sub>OCC-410</sub> | CVPR | [source](<https://github.com/chtsy/buol>) | [filename](<https://drive.google.com/file/d/1DoRIc5-iMQNixTJ8EQc2h8VCb8NgEc6_/view>) | — |
