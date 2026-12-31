<a id="top"></a>

# Paper Collection

[Home](README.md#paper-collection) · [Survey PDF](docs/survey.pdf) · [Reference Index](reference-index.md) · [Online sources](#online)

- [Scope and Comparison with Existing Surveys](#sec-1-2)
- [Vision–Language–Action Models](#sec-2-1)
  - [Action Tokenization and Autoregressive Modeling](#sec-2-1-1)
  - [Diffusion and Flow-Based Action Modeling](#sec-2-1-2)
  - [Latent Action Learning and Transfer](#sec-2-1-3)
  - [Reasoning-Augmented Action Modeling](#sec-2-1-4)
- [World–Action Models](#sec-2-2)
  - [Predictive Representation Learning for Control](#sec-2-2-1)
  - [Joint World–Action Modeling](#sec-2-2-2)
  - [Efficient World–Action Inference](#sec-2-2-3)
  - [Model-Based Planning and Action Evaluation](#sec-2-2-4)
- [Agentic Models and Architectures](#sec-2-3)
  - [Integrated Reasoning–Action Models](#sec-2-3-1)
  - [Agent Control via Robot Interfaces](#sec-2-3-2)
  - [Hierarchical Agent–Policy Architectures](#sec-2-3-3)
  - [Shared Execution Mechanisms](#sec-2-3-x)
- [Agentic Data Engines for Embodied AI](#sec-3)
  - [Asset Generation](#sec-3-1)
  - [Scene Generation](#sec-3-2)
  - [Task Generation](#sec-3-3)
  - [Environment Generation](#sec-3-4)
- [Learning and Adaptation Policies](#sec-4)
  - [Policy Learning and Adaptation](#sec-4-1)
    - [Policy Post-Training](#sec-4-1-1)
    - [Test-Time Training and Adaptation](#sec-4-1-2)
  - [Memory, Skill, and Program Learning](#sec-4-2)
    - [Experience Memory and Knowledge Consolidation](#sec-4-2-1)
    - [Skill Acquisition and Program Learning](#sec-4-2-2)
  - [Continual and Lifelong Robot Learning](#sec-4-3)
    - [Continual Reinforcement Learning](#sec-4-3-1)
    - [Capability Retention and Cross-Task Transfer](#sec-4-3-2)
- [Toward Recursive Self-Improvement](#sec-5)
  - [A Unified Framework for Self-Improvement](#sec-5-1)
  - [Evolution of Embodied Capabilities](#sec-5-2)
  - [Evolution of Learning Experience](#sec-5-3)
  - [Evolution of Improvement Mechanisms](#sec-5-4)
- [Benchmarks and Evaluation Protocols](#sec-6-1)
  - [Manipulation Capabilities](#sec-6-1-1)
  - [Generalization and Robustness](#sec-6-1-2)
  - [Agentic Execution and Recovery](#sec-6-1-3)
  - [Continual Learning and Self-Improvement](#sec-6-1-4)
- [Open Challenges and Future Directions](#sec-6-2)
  - [Open Challenges](#sec-6-2-1)
  - [Future Directions](#sec-6-2-2)
  - [Discussion: From Robot-Use Agents to Physical RSI](#sec-6-3)
- [Technical Blogs, News & Project Releases](#online)

<a id="sec-1-2"></a>

## Scope and Comparison with Existing Surveys

- Recursive Self-Improvement in Embodied Agents: What the Robot Experiments Show [[arXiv2026]](https://arxiv.org/abs/2612.06775 "2026-12-04") <sup><a href="reference-index.md#ref-22">[22]</a></sup>

- Agentic Robotics: A Functional Perspective [[arXiv2026]](https://arxiv.org/abs/2611.39572 "2026-11-29") <sup><a href="reference-index.md#ref-18">[18]</a></sup>

- RoboAgentLab: A Taxonomy and Open Research Platform for Agentic Robotics Across Acting, Building, and Evolving [[arXiv2026]](https://arxiv.org/abs/2611.39431 "2026-11-29") <sup><a href="reference-index.md#ref-20">[20]</a></sup>

- A Survey of Agentic Robotics: Toward Continual Self-Improvement [[Preprints.org 2026]](https://www.preprints.org/manuscript/202610.2747 "2026-10-28") <sup><a href="reference-index.md#ref-19">[19]</a></sup>

- Toward Recursive Self-Improvement in Physical AI [[arXiv2026]](https://arxiv.org/abs/2610.29677 "2026-10-21") <sup><a href="reference-index.md#ref-14">[14]</a></sup>

- Who Improves the Robot? Toward Physical Recursive Self-Improvement [[arXiv2026]](https://arxiv.org/abs/2610.18842 "2026-10-13") [[Code]](https://github.com/SAIL-Research-Lab/Physical-RSI) [![GitHub stars](https://img.shields.io/github/stars/SAIL-Research-Lab/Physical-RSI.svg?style=social&label=Star)](https://github.com/SAIL-Research-Lab/Physical-RSI) <sup><a href="reference-index.md#ref-21">[21]</a></sup>

<p align="right">(<a href="#top">back to top</a>)</p>

<a id="sec-2-1"></a>

## Vision–Language–Action Models

<a id="sec-2-1-1"></a>

### Action Tokenization and Autoregressive Modeling

- MolmoAct2: Action Reasoning Models for Real-World Deployment (MolmoAct2 / OpenFAST) [[arXiv2026]](https://arxiv.org/abs/2605.02881 "2026-05-04") [[Code]](https://github.com/allenai/molmoact2) [![GitHub stars](https://img.shields.io/github/stars/allenai/molmoact2.svg?style=social&label=Star)](https://github.com/allenai/molmoact2) <sup><a href="reference-index.md#ref-35">[35]</a></sup>

- VQ-VLA: Improving Vision-Language-Action Models via Scaling Vector-Quantized Action Tokenizers [[ICCV2025]](https://arxiv.org/abs/2507.01016 "2025-07-01") [[Code]](https://github.com/xiaoxiao0406/VQ-VLA) [![GitHub stars](https://img.shields.io/github/stars/xiaoxiao0406/VQ-VLA.svg?style=social&label=Star)](https://github.com/xiaoxiao0406/VQ-VLA) <sup><a href="reference-index.md#ref-36">[36]</a></sup>

- Fine-Tuning Vision-Language-Action Models: Optimizing Speed and Success (OpenVLA-OFT) [[arXiv2025]](https://arxiv.org/abs/2502.19645 "2025-02-27") [[Code]](https://github.com/moojink/openvla-oft) [![GitHub stars](https://img.shields.io/github/stars/moojink/openvla-oft.svg?style=social&label=Star)](https://github.com/moojink/openvla-oft) [[Project]](https://openvla-oft.github.io/)

- FAST: Efficient Action Tokenization for Vision-Language-Action Models [[arXiv2025]](https://arxiv.org/abs/2501.09747 "2025-01-16") <sup><a href="reference-index.md#ref-34">[34]</a></sup>

- OpenVLA: An Open-Source Vision-Language-Action Model [[CoRL2024]](https://arxiv.org/abs/2406.09246 "2024-06-13") [[Code]](https://github.com/openvla/openvla) [![GitHub stars](https://img.shields.io/github/stars/openvla/openvla.svg?style=social&label=Star)](https://github.com/openvla/openvla) <sup><a href="reference-index.md#ref-1">[1]</a></sup>

- RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control [[CoRL2023]](https://arxiv.org/abs/2307.15818 "2023-07-28") [[Project]](https://robotics-transformer2.github.io/) <sup><a href="reference-index.md#ref-33">[33]</a></sup>

- RT-1: Robotics Transformer for Real-World Control at Scale [[arXiv2022]](https://arxiv.org/abs/2212.06817 "2022-12-13") [[Code]](https://github.com/google-research/robotics_transformer) [![GitHub stars](https://img.shields.io/github/stars/google-research/robotics_transformer.svg?style=social&label=Star)](https://github.com/google-research/robotics_transformer) [[Project]](https://robotics-transformer1.github.io/) <sup><a href="reference-index.md#ref-32">[32]</a></sup>

<a id="sec-2-1-2"></a>

### Diffusion and Flow-Based Action Modeling

- From Foundation to Application: Improving VLA Models in Practice (LingBot-VLA 2.0) [[arXiv2026]](https://arxiv.org/abs/2607.06403 "2026-07-07")

- π0.7: A Steerable Generalist Robotic Foundation Model with Emergent Capabilities [[arXiv2026]](https://arxiv.org/abs/2604.15483 "2026-04-16") <sup><a href="reference-index.md#ref-42">[42]</a></sup>

- A Pragmatic VLA Foundation Model (LingBot-VLA) [[arXiv2026]](https://arxiv.org/abs/2601.18692 "2026-01-26")

- X-VLA: Soft-Prompted Transformer as Scalable Cross-Embodiment Vision-Language-Action Model [[arXiv2025]](https://arxiv.org/abs/2510.10274 "2025-10-11") <sup><a href="reference-index.md#ref-40">[40]</a></sup>

- Discrete Diffusion VLA: Bringing Discrete Diffusion to Action Decoding in Vision-Language-Action Policies [[arXiv2025]](https://arxiv.org/abs/2508.20072 "2025-08-27")

- EfficientVLA: Training-Free Acceleration and Compression for Vision-Language-Action Models [[arXiv2025]](https://arxiv.org/abs/2506.10100 "2025-06-11")

- SmolVLA: A Vision-Language-Action Model for Affordable and Efficient Robotics [[arXiv2025]](https://arxiv.org/abs/2506.01844 "2025-06-02") [[Code]](https://github.com/huggingface/lerobot) [![GitHub stars](https://img.shields.io/github/stars/huggingface/lerobot.svg?style=social&label=Star)](https://github.com/huggingface/lerobot) <sup><a href="reference-index.md#ref-43">[43]</a></sup>

- π0.5: a Vision-Language-Action Model with Open-World Generalization [[CoRL2025]](https://arxiv.org/abs/2504.16054 "2025-04-22") [[Code]](https://github.com/Physical-Intelligence/openpi) [![GitHub stars](https://img.shields.io/github/stars/Physical-Intelligence/openpi.svg?style=social&label=Star)](https://github.com/Physical-Intelligence/openpi) <sup><a href="reference-index.md#ref-41">[41]</a></sup>

- HybridVLA: Collaborative Diffusion and Autoregression in a Unified Vision-Language-Action Model [[arXiv2025]](https://arxiv.org/abs/2503.10631 "2025-03-13") [[Code]](https://github.com/PKU-HMI-Lab/Hybrid-VLA) [![GitHub stars](https://img.shields.io/github/stars/PKU-HMI-Lab/Hybrid-VLA.svg?style=social&label=Star)](https://github.com/PKU-HMI-Lab/Hybrid-VLA) [[Project]](https://hybrid-vla.github.io/)

- DiffusionVLA: Scaling Robot Foundation Models via Unified Diffusion and Autoregression [[ICML2025]](https://arxiv.org/abs/2412.03293 "2024-12-04") [[Project]](https://diffusion-vla.github.io/) <sup><a href="reference-index.md#ref-39">[39]</a></sup>

- π0: A Vision-Language-Action Flow Model for General Robot Control [[arXiv2024]](https://arxiv.org/abs/2410.24164 "2024-10-31") [[Code]](https://github.com/Physical-Intelligence/openpi) [![GitHub stars](https://img.shields.io/github/stars/Physical-Intelligence/openpi.svg?style=social&label=Star)](https://github.com/Physical-Intelligence/openpi) <sup><a href="reference-index.md#ref-28">[28]</a></sup>

- RDT-1B: A Diffusion Foundation Model for Bimanual Manipulation [[ICLR2025]](https://arxiv.org/abs/2410.07864 "2024-10-10") [[Code]](https://github.com/thu-ml/RoboticsDiffusionTransformer) [![GitHub stars](https://img.shields.io/github/stars/thu-ml/RoboticsDiffusionTransformer.svg?style=social&label=Star)](https://github.com/thu-ml/RoboticsDiffusionTransformer)

- Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware (ACT / ALOHA) [[RSS2023]](https://arxiv.org/abs/2304.13705 "2023-04-23") [[Code]](https://github.com/tonyzhaozh/act) [![GitHub stars](https://img.shields.io/github/stars/tonyzhaozh/act.svg?style=social&label=Star)](https://github.com/tonyzhaozh/act) [[Project]](https://tonyzhaozh.github.io/aloha/) <sup><a href="reference-index.md#ref-37">[37]</a></sup>

- Diffusion Policy: Visuomotor Policy Learning via Action Diffusion [[RSS2023]](https://arxiv.org/abs/2303.04137 "2023-03-07") [[Code]](https://github.com/real-stanford/diffusion_policy) [![GitHub stars](https://img.shields.io/github/stars/real-stanford/diffusion_policy.svg?style=social&label=Star)](https://github.com/real-stanford/diffusion_policy) <sup><a href="reference-index.md#ref-38">[38]</a></sup>

<a id="sec-2-1-3"></a>

### Latent Action Learning and Transfer

- LARA: Latent Action Representation Alignment for Vision-Language-Action Models [[ICML2026]](https://arxiv.org/abs/2606.07100 "2026-06-05") [[Code]](https://github.com/lmy1001/LARA) [![GitHub stars](https://img.shields.io/github/stars/lmy1001/LARA.svg?style=social&label=Star)](https://github.com/lmy1001/LARA) [[Project]](https://lmy1001.github.io/ICML26_LARA/) <sup><a href="reference-index.md#ref-48">[48]</a></sup>

- From Pixels to Tokens: A Systematic Study of Latent Action Supervision for Vision-Language-Action Models [[arXiv2026]](https://arxiv.org/abs/2605.04678 "2026-05-06") <sup><a href="reference-index.md#ref-47">[47]</a></sup>

- UniVLA: Learning to Act Anywhere with Task-centric Latent Actions [[arXiv2025]](https://arxiv.org/abs/2505.06111 "2025-05-09") [[Code]](https://github.com/OpenDriveLab/UniVLA) [![GitHub stars](https://img.shields.io/github/stars/OpenDriveLab/UniVLA.svg?style=social&label=Star)](https://github.com/OpenDriveLab/UniVLA) <sup><a href="reference-index.md#ref-45">[45]</a></sup>

- Universal Actions for Enhanced Embodied Foundation Models (UniAct) [[CVPR2025]](https://arxiv.org/abs/2501.10105 "2025-01-17") <sup><a href="reference-index.md#ref-46">[46]</a></sup>

- Latent Action Pretraining from Videos (LAPA) [[ICLR2025]](https://arxiv.org/abs/2410.11758 "2024-10-15") <sup><a href="reference-index.md#ref-44">[44]</a></sup>

<a id="sec-2-1-4"></a>

### Reasoning-Augmented Action Modeling

- MolmoAct2: Action Reasoning Models for Real-World Deployment (MolmoAct2 / OpenFAST) [[arXiv2026]](https://arxiv.org/abs/2605.02881 "2026-05-04") [[Code]](https://github.com/allenai/molmoact2) [![GitHub stars](https://img.shields.io/github/stars/allenai/molmoact2.svg?style=social&label=Star)](https://github.com/allenai/molmoact2) <sup><a href="reference-index.md#ref-35">[35]</a></sup>

- Fast-ThinkAct: Efficient Vision-Language-Action Reasoning via Verbalizable Latent Planning [[arXiv2026]](https://arxiv.org/abs/2601.09708 "2026-01-14") <sup><a href="reference-index.md#ref-54">[54]</a></sup>

- InternVLA-M1: A Spatially Guided Vision-Language-Action Framework for Generalist Robot Policy [[arXiv2025]](https://arxiv.org/abs/2510.13778 "2025-10-15") [[Code]](https://github.com/InternRobotics/InternVLA-M1) [![GitHub stars](https://img.shields.io/github/stars/InternRobotics/InternVLA-M1.svg?style=social&label=Star)](https://github.com/InternRobotics/InternVLA-M1) <sup><a href="reference-index.md#ref-53">[53]</a></sup>

- Gemini Robotics 1.5: Pushing the Frontier of Generalist Robots with Advanced Embodied Reasoning, Thinking, and Motion Transfer [[arXiv2025]](https://arxiv.org/abs/2510.03342 "2025-10-02") <sup><a href="reference-index.md#ref-49">[49]</a></sup>

- MolmoAct: Action Reasoning Models that can Reason in Space [[ICRA2026]](https://arxiv.org/abs/2508.07917 "2025-08-11") [[Code]](https://github.com/allenai/molmoact) [![GitHub stars](https://img.shields.io/github/stars/allenai/molmoact.svg?style=social&label=Star)](https://github.com/allenai/molmoact) <sup><a href="reference-index.md#ref-52">[52]</a></sup>

- CoT-VLA: Visual Chain-of-Thought Reasoning for Vision-Language-Action Models [[CVPR2025]](https://arxiv.org/abs/2503.22020 "2025-03-27") <sup><a href="reference-index.md#ref-50">[50]</a></sup>

- Magma: A Foundation Model for Multimodal AI Agents [[CVPR2025]](https://arxiv.org/abs/2502.13130 "2025-02-18") [[Code]](https://github.com/microsoft/Magma) [![GitHub stars](https://img.shields.io/github/stars/microsoft/Magma.svg?style=social&label=Star)](https://github.com/microsoft/Magma) [[Project]](https://microsoft.github.io/Magma/) <sup><a href="reference-index.md#ref-51">[51]</a></sup>

<p align="right">(<a href="#top">back to top</a>)</p>

<a id="sec-2-2"></a>

## World–Action Models

<a id="sec-2-2-1"></a>

### Predictive Representation Learning for Control

- Video Prediction Policy 2: Predict Better, Act Better (VPP2) [[arXiv2026]](https://arxiv.org/abs/2610.10270 "2026-10-07") <sup><a href="reference-index.md#ref-58">[58]</a></sup>

- Video Prediction Policy: A Generalist Robot Policy with Predictive Visual Representations (VPP) [[arXiv2024]](https://arxiv.org/abs/2412.14803 "2024-12-19") [[Project]](https://video-prediction-policy.github.io/) <sup><a href="reference-index.md#ref-57">[57]</a></sup>

- GR-2: A Generative Video-Language-Action Model with Web-Scale Knowledge for Robot Manipulation [[arXiv2024]](https://arxiv.org/abs/2410.06158 "2024-10-08") [[Project]](https://gr2-manipulation.github.io/) <sup><a href="reference-index.md#ref-56">[56]</a></sup>

- Unleashing Large-Scale Video Generative Pre-training for Visual Robot Manipulation (GR-1) [[ICLR2024]](https://arxiv.org/abs/2312.13139 "2023-12-20") [[Code]](https://github.com/bytedance/GR-1) [![GitHub stars](https://img.shields.io/github/stars/bytedance/GR-1.svg?style=social&label=Star)](https://github.com/bytedance/GR-1) [[Project]](https://gr1-manipulation.github.io/) <sup><a href="reference-index.md#ref-55">[55]</a></sup>

<a id="sec-2-2-2"></a>

### Joint World–Action Modeling

- OpenWAM: An Open, Modular Exploration Towards Systematic World-Action Model Pretraining [[arXiv2026]](https://arxiv.org/abs/2609.07398 "2026-09-07") [[Code]](https://github.com/OpenWAM/OpenWAM) [![GitHub stars](https://img.shields.io/github/stars/OpenWAM/OpenWAM.svg?style=social&label=Star)](https://github.com/OpenWAM/OpenWAM) <sup><a href="reference-index.md#ref-61">[61]</a></sup>

- Native Video-Action Pretraining for Generalizable Robot Control (LingBot-VA 2.0) [[arXiv2026]](https://arxiv.org/abs/2607.08639 "2026-07-09")

- EgoWAM: World Action Models Beyond Pixels with In-the-Wild Egocentric Human Data [[Robot World Models 2026]](https://arxiv.org/abs/2607.08436 "2026-07-08") <sup><a href="reference-index.md#ref-65">[65]</a></sup>

- WALL-WM: Carving World Action Modeling at the Event Joints [[arXiv2026]](https://arxiv.org/abs/2606.01955 "2026-06-01") [[Code]](https://github.com/X-Square-Robot/wall-wm) [![GitHub stars](https://img.shields.io/github/stars/X-Square-Robot/wall-wm.svg?style=social&label=Star)](https://github.com/X-Square-Robot/wall-wm) <sup><a href="reference-index.md#ref-66">[66]</a></sup>

- Unified 4D World Action Modeling from Video Priors with Asynchronous Denoising (X-WAM) [[arXiv2026]](https://arxiv.org/abs/2604.26694 "2026-04-29") <sup><a href="reference-index.md#ref-64">[64]</a></sup>

- World Action Models are Zero-shot Policies (DreamZero) [[arXiv2026]](https://arxiv.org/abs/2602.15922 "2026-02-17") [[Code]](https://github.com/dreamzero0/dreamzero) [![GitHub stars](https://img.shields.io/github/stars/dreamzero0/dreamzero.svg?style=social&label=Star)](https://github.com/dreamzero0/dreamzero) [[Project]](https://dreamzero0.github.io/) <sup><a href="reference-index.md#ref-2">[2]</a></sup>

- Causal World Modeling for Robot Control (LingBot-VA) [[arXiv2026]](https://arxiv.org/abs/2601.21998 "2026-01-29") <sup><a href="reference-index.md#ref-63">[63]</a></sup>

- Motus: A Unified Latent Action World Model [[CVPR2026]](https://arxiv.org/abs/2512.13030 "2025-12-15") [[Code]](https://github.com/thu-ml/Motus) [![GitHub stars](https://img.shields.io/github/stars/thu-ml/Motus.svg?style=social&label=Star)](https://github.com/thu-ml/Motus) [[Project]](https://motus-robotics.github.io/motus) <sup><a href="reference-index.md#ref-62">[62]</a></sup>

- VideoVLA: Video Generators Can Be Generalizable Robot Manipulators [[NeurIPS2025]](https://arxiv.org/abs/2512.06963 "2025-12-07") [[Code]](https://github.com/VideoVLA-Project/VideoVLA) [![GitHub stars](https://img.shields.io/github/stars/VideoVLA-Project/VideoVLA.svg?style=social&label=Star)](https://github.com/VideoVLA-Project/VideoVLA) [[Project]](https://videovla-nips2025.github.io/) <sup><a href="reference-index.md#ref-59">[59]</a></sup>

- Unified World Models: Coupling Video and Action Diffusion for Pretraining on Large Robotic Datasets (UWM) [[arXiv2025]](https://arxiv.org/abs/2504.02792 "2025-04-03") [[Code]](https://github.com/WEIRDLabUW/unified-world-model) [![GitHub stars](https://img.shields.io/github/stars/WEIRDLabUW/unified-world-model.svg?style=social&label=Star)](https://github.com/WEIRDLabUW/unified-world-model) [[Project]](https://weirdlabuw.github.io/uwm/) <sup><a href="reference-index.md#ref-60">[60]</a></sup>

<a id="sec-2-2-3"></a>

### Efficient World–Action Inference

- Sparse-WAM: Accelerating World Action Models via Action-Guided Sparse Imagination [[arXiv2026]](https://arxiv.org/abs/2609.38984 "2026-09-30") <sup><a href="reference-index.md#ref-71">[71]</a></sup>

- InternW0-∆: A World Action Model Bridging Predictive Dynamics and Actions with 20K+ Hours of Open Data [[arXiv2026]](https://arxiv.org/abs/2609.31394 "2026-09-25") <sup><a href="reference-index.md#ref-68">[68]</a></sup>

- Faster-WAM: Efficient Inference-Time Future Conditioning for Robust World Action Models [[arXiv2026]](https://arxiv.org/abs/2608.04404 "2026-08-05") [[Code]](https://github.com/hustvl/FasterWAM) [![GitHub stars](https://img.shields.io/github/stars/hustvl/FasterWAM.svg?style=social&label=Star)](https://github.com/hustvl/FasterWAM) <sup><a href="reference-index.md#ref-70">[70]</a></sup>

- Faster-WAM: Do World Action Models Need Deep Action Modules? [[arXiv2026]](https://arxiv.org/abs/2608.02365 "2026-08-03") <sup><a href="reference-index.md#ref-29">[29]</a></sup>

- GigaWorld-Policy-0.5: A Faster and Stronger WAM Empowered by AutoResearch [[arXiv2026]](https://arxiv.org/abs/2607.13960 "2026-07-15") [[Code]](https://github.com/open-gigaai/giga-world-policy) [![GitHub stars](https://img.shields.io/github/stars/open-gigaai/giga-world-policy.svg?style=social&label=Star)](https://github.com/open-gigaai/giga-world-policy) [[Project]](https://open-gigaai.github.io/giga-world-policy/) <sup><a href="reference-index.md#ref-69">[69]</a></sup>

- Being-H0.7: A Latent World-Action Model from Egocentric Videos [[arXiv2026]](https://arxiv.org/abs/2605.00078 "2026-04-30") <sup><a href="reference-index.md#ref-67">[67]</a></sup>

- GigaWorld-Policy: An Efficient Action-Centered World–Action Model [[arXiv2026]](https://arxiv.org/abs/2603.17240 "2026-03-18") [[Code]](https://github.com/GigaAI-research/GigaWorld-Policy) [![GitHub stars](https://img.shields.io/github/stars/GigaAI-research/GigaWorld-Policy.svg?style=social&label=Star)](https://github.com/GigaAI-research/GigaWorld-Policy) [[Project]](https://gigaai-research.github.io/GigaWorld-Policy/)

- Fast-WAM: Do World Action Models Need Test-time Future Imagination? [[arXiv2026]](https://arxiv.org/abs/2603.16666 "2026-03-17") [[Code]](https://github.com/yuantianyuan01/FastWAM) [![GitHub stars](https://img.shields.io/github/stars/yuantianyuan01/FastWAM.svg?style=social&label=Star)](https://github.com/yuantianyuan01/FastWAM) [[Project]](https://yuantianyuan01.github.io/FastWAM/)

<a id="sec-2-2-4"></a>

### Model-Based Planning and Action Evaluation

- When Does Test-Time Search Help World Action Models? An Empirical Audit of Candidate Selection and Simulator Integrity [[arXiv2026]](https://arxiv.org/abs/2610.41970 "2026-10-30") <sup><a href="reference-index.md#ref-74">[74]</a></sup>

- How Much Can Best-of-N Help a World Action Model? Measuring Selectable Headroom and Realizing It in Closed Loop [[arXiv2026]](https://arxiv.org/abs/2610.37196 "2026-10-27") <sup><a href="reference-index.md#ref-73">[73]</a></sup>

- Motus2: A Self-Evolving General World Model for Dexterous Manipulation [[arXiv2026]](https://arxiv.org/abs/2608.30237 "2026-08-31") [[Code]](https://github.com/shengshu-ai/Motus2) [![GitHub stars](https://img.shields.io/github/stars/shengshu-ai/Motus2.svg?style=social&label=Star)](https://github.com/shengshu-ai/Motus2) [[Project]](https://motus-robotics.github.io/motus2/) <sup><a href="reference-index.md#ref-3">[3]</a></sup>

- ABot-PhysWorld: Interactive World Foundation Model for Robotic Manipulation with Physics Alignment [[arXiv2026]](https://arxiv.org/abs/2603.23376 "2026-03-24") <sup><a href="reference-index.md#ref-72">[72]</a></sup>

- Cosmos Policy: Fine-Tuning Video Models for Visuomotor Control and Planning [[arXiv2026]](https://arxiv.org/abs/2601.16163 "2026-01-22") [[Code]](https://github.com/NVlabs/cosmos-policy) [![GitHub stars](https://img.shields.io/github/stars/NVlabs/cosmos-policy.svg?style=social&label=Star)](https://github.com/NVlabs/cosmos-policy) <sup><a href="reference-index.md#ref-30">[30]</a></sup>

<p align="right">(<a href="#top">back to top</a>)</p>

<a id="sec-2-3"></a>

## Agentic Models and Architectures

[Table I](agentic-architectures.md) · [PDF](docs/agentic-architectures.pdf)

<a id="sec-2-3-1"></a>

### Integrated Reasoning–Action Models

- Agentic World Action Models (AW-0) [[arXiv2026]](https://arxiv.org/abs/2610.30136 "2026-10-21") <sup><a href="reference-index.md#ref-78">[78]</a></sup>

- ACE-Brain-0.5: A Unified Embodied Foundational Model for Physical Agentic AI [[arXiv2026]](https://arxiv.org/abs/2607.04426 "2026-07-05") [[Code]](https://github.com/DAXIAORobotics/ACE-Brain-0.5) [![GitHub stars](https://img.shields.io/github/stars/DAXIAORobotics/ACE-Brain-0.5.svg?style=social&label=Star)](https://github.com/DAXIAORobotics/ACE-Brain-0.5) <sup><a href="reference-index.md#ref-77">[77]</a></sup>

- TwinBrainVLA: Unleashing the Potential of Generalist VLMs for Embodied Tasks via Asymmetric Mixture-of-Transformers [[arXiv2026]](https://arxiv.org/abs/2601.14133 "2026-01-20") <sup><a href="reference-index.md#ref-76">[76]</a></sup>

- OneTwoVLA: A Unified Vision-Language-Action Model with Adaptive Reasoning [[arXiv2025]](https://arxiv.org/abs/2505.11917 "2025-05-17") <sup><a href="reference-index.md#ref-75">[75]</a></sup>

- Skill Transformer: A Monolithic Policy for Mobile Manipulation [[ICCV2023]](https://arxiv.org/abs/2308.09873 "2023-08-19") <sup><a href="reference-index.md#ref-92">[92]</a></sup>

<a id="sec-2-3-2"></a>

### Agent Control via Robot Interfaces

- CaPtain: A Pipeline for Post-Training Code-as-Policy Robot Agents [[arXiv2026]](https://arxiv.org/abs/2610.40799 "2026-10-29") <sup><a href="reference-index.md#ref-93">[93]</a></sup>

- SEAR: Self-Evolving Agentic Robotics [[arXiv2026]](https://arxiv.org/abs/2610.18792 "2026-10-13") [[Code]](https://github.com/Self-Evolving-Agentic-Robotics/SEAR) [![GitHub stars](https://img.shields.io/github/stars/Self-Evolving-Agentic-Robotics/SEAR.svg?style=social&label=Star)](https://github.com/Self-Evolving-Agentic-Robotics/SEAR) <sup><a href="reference-index.md#ref-26">[26]</a></sup>

- OpenRUA: Robot-Use Agents Are Zero-Shot Visuomotor Policies [[arXiv2026]](https://arxiv.org/abs/2610.02459 "2026-10-01") <sup><a href="reference-index.md#ref-85">[85]</a></sup>

- World Action Agent: Harnessing VLMs for robot manipulation via world action rehearsal [[arXiv2026]](https://arxiv.org/abs/2609.29964 "2026-09-24") <sup><a href="reference-index.md#ref-84">[84]</a></sup>

- An Unexpected Robot Policy: Early Evaluations of GPT-6 Astra on RoboDojo and Beyond (RoboProbe) [[arXiv2026]](https://arxiv.org/abs/2609.24170 "2026-09-21") <sup><a href="reference-index.md#ref-97">[97]</a></sup>

- Transferring the Intelligence of VLMs to Robotic Control (RoboDawn) [[arXiv2026]](https://arxiv.org/abs/2609.22966 "2026-09-19") <sup><a href="reference-index.md#ref-83">[83]</a></sup>

- Agent as Policy for Robotic Manipulation [[arXiv2026]](https://arxiv.org/abs/2609.12541 "2026-09-11") [[Code]](https://github.com/agent-as-policy-2026/agent-as-policy) [![GitHub stars](https://img.shields.io/github/stars/agent-as-policy-2026/agent-as-policy.svg?style=social&label=Star)](https://github.com/agent-as-policy-2026/agent-as-policy) <sup><a href="reference-index.md#ref-82">[82]</a></sup>

- ETA: A New Agentic Paradigm for Embodied Tasks [[arXiv2026]](https://arxiv.org/abs/2608.03924 "2026-08-04") <sup><a href="reference-index.md#ref-96">[96]</a></sup>

- CaP-X: A Framework for Benchmarking and Improving Coding Agents for Robot Manipulation [[ICML2026]](https://arxiv.org/abs/2603.22435 "2026-03-23") [[Code]](https://github.com/capgym/cap-x) [![GitHub stars](https://img.shields.io/github/stars/capgym/cap-x.svg?style=social&label=Star)](https://github.com/capgym/cap-x) <sup><a href="reference-index.md#ref-94">[94]</a></sup>

- OmniManip: Towards General Robotic Manipulation via Object-Centric Interaction Primitives as Spatial Constraints [[CVPR2025]](https://arxiv.org/abs/2501.03841 "2025-01-07") [[Project]](https://omnimanip.github.io/) <sup><a href="reference-index.md#ref-95">[95]</a></sup>

- ReKep: Spatio-Temporal Reasoning of Relational Keypoint Constraints for Robotic Manipulation [[CoRL2024]](https://arxiv.org/abs/2409.01652 "2024-09-03") [[Code]](https://github.com/huangwl18/ReKep) [![GitHub stars](https://img.shields.io/github/stars/huangwl18/ReKep.svg?style=social&label=Star)](https://github.com/huangwl18/ReKep) [[Project]](https://rekep-robot.github.io/) <sup><a href="reference-index.md#ref-81">[81]</a></sup>

- VoxPoser: Composable 3D Value Maps for Robotic Manipulation with Language Models [[CoRL2023]](https://arxiv.org/abs/2307.05973 "2023-07-12") [[Code]](https://github.com/huangwl18/VoxPoser) [![GitHub stars](https://img.shields.io/github/stars/huangwl18/VoxPoser.svg?style=social&label=Star)](https://github.com/huangwl18/VoxPoser) [[Project]](https://voxposer.github.io/) <sup><a href="reference-index.md#ref-80">[80]</a></sup>

- Code as Policies: Language Model Programs for Embodied Control [[ICRA2023]](https://arxiv.org/abs/2209.07753 "2022-09-16") [[Project]](https://code-as-policies.github.io/) <sup><a href="reference-index.md#ref-79">[79]</a></sup>

<a id="sec-2-3-3"></a>

### Hierarchical Agent–Policy Architectures

- AWAM-0: Agentic World Action Model for Embodied Intelligence [[arXiv2026]](https://arxiv.org/abs/2611.39553 "2026-11-29") [[Project]](https://ruiqi-song.github.io/AWAM/) <sup><a href="reference-index.md#ref-91">[91]</a></sup>

- Dream What I Can: Sparse Visual Planning for Long-Horizon Robot Manipulation [[arXiv2026]](https://arxiv.org/abs/2610.24981 "2026-10-18") <sup><a href="reference-index.md#ref-90">[90]</a></sup>

- LAW: Unifying Language, Action, and World Modeling for Agentic Physical Intelligence [[arXiv2026]](https://arxiv.org/abs/2610.23334 "2026-10-16") <sup><a href="reference-index.md#ref-89">[89]</a></sup>

- HarnessWAM: Bridging Prediction and Deliberation in World Action Models [[arXiv2026]](https://arxiv.org/abs/2608.09516 "2026-08-10") <sup><a href="reference-index.md#ref-88">[88]</a></sup>

- Addressing the Orchestration Gap in Generalist Robots via Physical Agency (Pigey) [[arXiv2026]](https://arxiv.org/abs/2607.21725 "2026-07-23") [[Code]](https://github.com/lianegalanti/Pigey) [![GitHub stars](https://img.shields.io/github/stars/lianegalanti/Pigey.svg?style=social&label=Star)](https://github.com/lianegalanti/Pigey) [[Project]](https://lianegalanti.github.io/Pigey/) <sup><a href="reference-index.md#ref-102">[102]</a></sup>

- RoboHarness: Memory-Driven Orchestration of Heterogeneous Robot Policies for Long-Horizon Planning [[arXiv2026]](https://arxiv.org/abs/2607.18060 "2026-07-20") <sup><a href="reference-index.md#ref-31">[31]</a></sup>

- Harness VLA: Steering Frozen VLAs into Reliable Manipulation Primitives via Memory-Guided Agents [[arXiv2026]](https://arxiv.org/abs/2607.08448 "2026-07-09") <sup><a href="reference-index.md#ref-6">[6]</a></sup>

- Cortex: A Bidirectionally Aligned Embodied Agent Framework for Long-horizon Manipulation [[arXiv2026]](https://arxiv.org/abs/2607.05377 "2026-07-06") <sup><a href="reference-index.md#ref-87">[87]</a></sup>

- HoloAgent-0: A Unified Embodied Agent Framework with 3D Spatial Memory [[arXiv2026]](https://arxiv.org/abs/2606.23565 "2026-06-22") <sup><a href="reference-index.md#ref-107">[107]</a></sup>

- What Matters in Orchestrating Robot Policies: A Systematic Study of Hierarchical VLA Agents [[arXiv2026]](https://arxiv.org/abs/2606.10267 "2026-06-09") <sup><a href="reference-index.md#ref-100">[100]</a></sup>

- Gemini Robotics 1.5: Pushing the Frontier of Generalist Robots with Advanced Embodied Reasoning, Thinking, and Motion Transfer [[arXiv2025]](https://arxiv.org/abs/2510.03342 "2025-10-02") <sup><a href="reference-index.md#ref-49">[49]</a></sup>

- VLA-OS: Structuring and Dissecting Planning Representations and Paradigms in Vision-Language-Action Models [[NeurIPS2025]](https://arxiv.org/abs/2506.17561 "2025-06-21") [[Code]](https://github.com/HeegerGao/VLA-OS) [![GitHub stars](https://img.shields.io/github/stars/HeegerGao/VLA-OS.svg?style=social&label=Star)](https://github.com/HeegerGao/VLA-OS) [[Project]](https://nus-lins-lab.github.io/vlaos/) <sup><a href="reference-index.md#ref-99">[99]</a></sup>

- Agentic Robot: A Brain-Inspired Framework for Vision-Language-Action Models in Embodied Agents [[arXiv2025]](https://arxiv.org/abs/2505.23450 "2025-05-29") <sup><a href="reference-index.md#ref-101">[101]</a></sup>

- Hi Robot: Open-Ended Instruction Following with Hierarchical Vision-Language-Action Models [[ICML2025]](https://arxiv.org/abs/2502.19417 "2025-02-26") <sup><a href="reference-index.md#ref-86">[86]</a></sup>

- HAMSTER: Hierarchical Action Models for Open-World Robot Manipulation [[ICLR2025]](https://arxiv.org/abs/2502.05485 "2025-02-08") [[Code]](https://github.com/liyi14/HAMSTER_beta) [![GitHub stars](https://img.shields.io/github/stars/liyi14/HAMSTER_beta.svg?style=social&label=Star)](https://github.com/liyi14/HAMSTER_beta) [[Project]](https://hamster-robot.github.io/) <sup><a href="reference-index.md#ref-98">[98]</a></sup>

- EMOS: Embodiment-aware heterogeneous multi-robot operating system with LLM agents [[ICLR2025]](https://arxiv.org/abs/2410.22662 "2024-10-30") [[Code]](https://github.com/SgtVincent/EMOS) [![GitHub stars](https://img.shields.io/github/stars/SgtVincent/EMOS.svg?style=social&label=Star)](https://github.com/SgtVincent/EMOS) [[Project]](https://emos-project.github.io/) <sup><a href="reference-index.md#ref-105">[105]</a></sup>

- COHERENT: Collaboration of heterogeneous multirobot system with large language models [[ICRA2025]](https://arxiv.org/abs/2409.15146 "2024-09-23") [[Code]](https://github.com/MrKeee/COHERENT) [![GitHub stars](https://img.shields.io/github/stars/MrKeee/COHERENT.svg?style=social&label=Star)](https://github.com/MrKeee/COHERENT)

- Demonstrating OK-Robot: What Really Matters in Integrating Open-Knowledge Models for Robotics [[RSS2024]](https://www.roboticsproceedings.org/rss20/p091.html "2024-07-15") <sup><a href="reference-index.md#ref-106">[106]</a></sup>

- HYPERmotion: Learning Hybrid Behavior Planning for Autonomous Loco-manipulation [[CoRL2024]](https://arxiv.org/abs/2406.14655 "2024-06-20") [[Project]](https://hy-motion.github.io/)

- SMART-LLM: Smart Multi-Agent Robot Task Planning Using Large Language Models [[IROS2024]](https://arxiv.org/abs/2309.10062 "2023-09-18") [[Code]](https://github.com/SMARTlab-Purdue/SMART-LLM) [![GitHub stars](https://img.shields.io/github/stars/SMARTlab-Purdue/SMART-LLM.svg?style=social&label=Star)](https://github.com/SMARTlab-Purdue/SMART-LLM) <sup><a href="reference-index.md#ref-103">[103]</a></sup>

- RoCo: Dialectic multirobot collaboration with large language models [[ICRA2024]](https://arxiv.org/abs/2307.04738 "2023-07-10") [[Project]](https://project-roco.github.io/) <sup><a href="reference-index.md#ref-104">[104]</a></sup>

- Inner Monologue: Embodied Reasoning through Planning with Language Models [[arXiv2022]](https://arxiv.org/abs/2207.05608 "2022-07-12") [[Project]](https://innermonologue.github.io/) <sup><a href="reference-index.md#ref-5">[5]</a></sup>

- Do As I Can, Not As I Say: Grounding Language in Robotic Affordances [[CoRL2022]](https://arxiv.org/abs/2204.01691 "2022-04-04") <sup><a href="reference-index.md#ref-4">[4]</a></sup>

<a id="sec-2-3-x"></a>

### Shared Execution Mechanisms

- Towards Long-Horizon Embodied Agents with Tool-Aligned Vision-Language-Action Models (VLAs-as-Tools) [[arXiv2026]](https://arxiv.org/abs/2605.13119 "2026-05-13") <sup><a href="reference-index.md#ref-108">[108]</a></sup>

- Code-as-Monitor: Constraint-aware Visual Programming for Reactive and Proactive Robotic Failure Detection [[CVPR2025]](https://arxiv.org/abs/2412.04455 "2024-12-05") [[Project]](https://zhoues.github.io/Code-as-Monitor/) <sup><a href="reference-index.md#ref-112">[112]</a></sup>

- Towards Synergistic, Generalized, and Efficient Dual-System for Robotic Manipulation (RoboDual) [[arXiv2024]](https://arxiv.org/abs/2410.08001 "2024-10-10") [[Code]](https://github.com/OpenDriveLab/RoboDual) [![GitHub stars](https://img.shields.io/github/stars/OpenDriveLab/RoboDual.svg?style=social&label=Star)](https://github.com/OpenDriveLab/RoboDual) [[Project]](https://robodual.github.io/) <sup><a href="reference-index.md#ref-109">[109]</a></sup>

- HiRT: Enhancing Robotic Control with Hierarchical Robot Transformers [[arXiv2024]](https://arxiv.org/abs/2410.05273 "2024-09-12") <sup><a href="reference-index.md#ref-110">[110]</a></sup>

- DoReMi: Grounding Language Model by Detecting and Recovering from Plan-Execution Misalignment [[IROS2024]](https://arxiv.org/abs/2307.00329 "2023-07-01") <sup><a href="reference-index.md#ref-111">[111]</a></sup>

- REFLECT: Summarizing Robot Experiences for Failure Explanation and Correction [[CoRL2023]](https://arxiv.org/abs/2306.15724 "2023-06-27") [[Code]](https://github.com/real-stanford/reflect) [![GitHub stars](https://img.shields.io/github/stars/real-stanford/reflect.svg?style=social&label=Star)](https://github.com/real-stanford/reflect) [[Project]](https://robot-reflect.github.io/) <sup><a href="reference-index.md#ref-113">[113]</a></sup>

<p align="right">(<a href="#top">back to top</a>)</p>

<a id="sec-3"></a>

## Agentic Data Engines for Embodied AI

<a id="sec-3-1"></a>

### Asset Generation

- RFW-A: Agentic Procedural Generation of 400K Articulated Assets over 500 Categories [[arXiv2026]](https://arxiv.org/abs/2610.40333 "2026-10-29") <sup><a href="reference-index.md#ref-119">[119]</a></sup>

- Towards Physically Grounded Articulated 3D Assets: A Multi-Agent Pipeline and Benchmark (Artisan) [[arXiv2026]](https://arxiv.org/abs/2610.13947 "2026-10-09") <sup><a href="reference-index.md#ref-117">[117]</a></sup>

- USDCraft: Geometrically grounded programmatic modeling of articulated 3D assets for simulation [[arXiv2026]](https://arxiv.org/abs/2610.11322 "2026-10-08")

- Awomo-SimDataEngine: Agentic Simulation-Ready World Generation [[arXiv2026]](https://arxiv.org/abs/2610.02274 "2026-10-01") <sup><a href="reference-index.md#ref-121">[121]</a></sup>

- EmbodiedGen V2: An Agentic, Simulation-Ready 3D World Engine for Embodied AI [[arXiv2026]](https://arxiv.org/abs/2607.07459 "2026-07-08") [[Code]](https://github.com/HorizonRobotics/EmbodiedGen) [![GitHub stars](https://img.shields.io/github/stars/HorizonRobotics/EmbodiedGen.svg?style=social&label=Star)](https://github.com/HorizonRobotics/EmbodiedGen) [[Project]](https://horizonrobotics.github.io/EmbodiedGen/) <sup><a href="reference-index.md#ref-120">[120]</a></sup>

- Articraft: An Agentic System for Scalable Articulated 3D Asset Generation [[arXiv2026]](https://arxiv.org/abs/2605.15187 "2026-05-14") [[Code]](https://github.com/articraftresearch/Articraft) [![GitHub stars](https://img.shields.io/github/stars/articraftresearch/Articraft.svg?style=social&label=Star)](https://github.com/articraftresearch/Articraft) [[Project]](https://articraft3d.github.io/) <sup><a href="reference-index.md#ref-116">[116]</a></sup>

- Native and Compact Structured Latents for 3D Generation (TRELLIS.2) [[CVPR2026]](https://arxiv.org/abs/2512.14692 "2025-12-16") [[Code]](https://github.com/microsoft/TRELLIS.2) [![GitHub stars](https://img.shields.io/github/stars/microsoft/TRELLIS.2.svg?style=social&label=Star)](https://github.com/microsoft/TRELLIS.2) [[Project]](https://microsoft.github.io/TRELLIS.2/) <sup><a href="reference-index.md#ref-115">[115]</a></sup>

- SAM 3D: 3Dfy anything in images [[arXiv2025]](https://arxiv.org/abs/2511.16624 "2025-11-20") <sup><a href="reference-index.md#ref-114">[114]</a></sup>

- Procedural Generation of Articulated Simulation-Ready Assets (ArtPG) [[arXiv2025]](https://arxiv.org/abs/2505.10755 "2025-05-15") <sup><a href="reference-index.md#ref-118">[118]</a></sup>

- Articulate-Anything: Automatic Modeling of Articulated Objects via a Vision-Language Foundation Model [[arXiv2024]](https://arxiv.org/abs/2410.13882 "2024-10-03") [[Code]](https://github.com/vlongle/articulate-anything) [![GitHub stars](https://img.shields.io/github/stars/vlongle/articulate-anything.svg?style=social&label=Star)](https://github.com/vlongle/articulate-anything) [[Project]](https://articulate-anything.github.io/)

<a id="sec-3-2"></a>

### Scene Generation

- SceneRig: An Agentic System for Simulation-Ready 3D Scene Reconstruction from Single Images [[arXiv2026]](https://arxiv.org/abs/2610.28585 "2026-10-20") <sup><a href="reference-index.md#ref-128">[128]</a></sup>

- EmbodiedSmith: Scaling Embodied Data through Recursive Self-Improvement Flywheel in Simulation [[arXiv2026]](https://arxiv.org/abs/2610.07969 "2026-10-06") <sup><a href="reference-index.md#ref-129">[129]</a></sup>

- ARSTAG: An Agentic Real2Sim2Real System for Task-Specific Robot Data Generation [[arXiv2026]](https://arxiv.org/abs/2609.24563 "2026-09-21") [[Project]](https://boweili666.github.io/ARSTAG/) <sup><a href="reference-index.md#ref-130">[130]</a></sup>

- GIF: Agentic Generation of Interactive and Functional Object Compositions for Robot Learning [[arXiv2026]](https://arxiv.org/abs/2609.05927 "2026-09-05") <sup><a href="reference-index.md#ref-127">[127]</a></sup>

- SAGE: Scalable Agentic 3D Scene Generation for Embodied AI [[arXiv2026]](https://arxiv.org/abs/2602.10116 "2026-02-10") [[Code]](https://github.com/NVlabs/sage) [![GitHub stars](https://img.shields.io/github/stars/NVlabs/sage.svg?style=social&label=Star)](https://github.com/NVlabs/sage) [[Project]](https://nvlabs.github.io/sage/) <sup><a href="reference-index.md#ref-125">[125]</a></sup>

- SceneSmith: Agentic Generation of Simulation-Ready Indoor Scenes [[ICML2026]](https://arxiv.org/abs/2602.09153 "2026-02-09") [[Code]](https://github.com/nepfaff/scenesmith) [![GitHub stars](https://img.shields.io/github/stars/nepfaff/scenesmith.svg?style=social&label=Star)](https://github.com/nepfaff/scenesmith) <sup><a href="reference-index.md#ref-9">[9]</a></sup>

- SceneWeaver: All-in-One 3D Scene Synthesis with an Extensible and Self-Reflective Agent [[NeurIPS2025]](https://arxiv.org/abs/2509.20414 "2025-09-24") [[Code]](https://github.com/Scene-Weaver/SceneWeaver) [![GitHub stars](https://img.shields.io/github/stars/Scene-Weaver/SceneWeaver.svg?style=social&label=Star)](https://github.com/Scene-Weaver/SceneWeaver) [[Project]](https://scene-weaver.github.io/) <sup><a href="reference-index.md#ref-124">[124]</a></sup>

- AgentWorld: An Interactive Simulation Platform for Scene Construction and Mobile Robotic Manipulation [[CoRL2025]](https://arxiv.org/abs/2508.07770 "2025-08-11") <sup><a href="reference-index.md#ref-123">[123]</a></sup>

- SceneEval: Evaluating Semantic Coherence in Text-Conditioned 3D Indoor Scene Synthesis [[WACV2026]](https://arxiv.org/abs/2503.14756 "2025-03-18") [[Code]](https://github.com/3dlg-hcvc/SceneEval) [![GitHub stars](https://img.shields.io/github/stars/3dlg-hcvc/SceneEval.svg?style=social&label=Star)](https://github.com/3dlg-hcvc/SceneEval) [[Project]](https://3dlg-hcvc.github.io/SceneEval/) <sup><a href="reference-index.md#ref-126">[126]</a></sup>

- Holodeck: Language Guided Generation of 3D Embodied AI Environments [[CVPR2024]](https://arxiv.org/abs/2312.09067 "2023-12-14") [[Code]](https://github.com/allenai/Holodeck) [![GitHub stars](https://img.shields.io/github/stars/allenai/Holodeck.svg?style=social&label=Star)](https://github.com/allenai/Holodeck) <sup><a href="reference-index.md#ref-122">[122]</a></sup>

- RoboGen: Towards Unleashing Infinite Data for Automated Robot Learning via Generative Simulation [[ICML2024]](https://arxiv.org/abs/2311.01455 "2023-11-02") [[Code]](https://github.com/Genesis-Embodied-AI/RoboGen) [![GitHub stars](https://img.shields.io/github/stars/Genesis-Embodied-AI/RoboGen.svg?style=social&label=Star)](https://github.com/Genesis-Embodied-AI/RoboGen) [[Project]](https://robogen-ai.github.io/) <sup><a href="reference-index.md#ref-8">[8]</a></sup>

<a id="sec-3-3"></a>

### Task Generation

- EmbodiedSmith: Scaling Embodied Data through Recursive Self-Improvement Flywheel in Simulation [[arXiv2026]](https://arxiv.org/abs/2610.07969 "2026-10-06") <sup><a href="reference-index.md#ref-129">[129]</a></sup>

- RoboGene: Diversity-Driven Agentic Task Generation Framework for VLA Pre-training [[arXiv2026]](https://arxiv.org/abs/2602.16444 "2026-02-18") <sup><a href="reference-index.md#ref-134">[134]</a></sup>

- Scene2Demo: Self-Evolving Embodied Data Generation via Object-Action Graph [[CVPR Workshop 2026]](https://arxiv.org/abs/2602.12065 "2026-02-12") [[Project]](https://scene2demo-anon.github.io/) <sup><a href="reference-index.md#ref-133">[133]</a></sup>

- GenSim2: Scaling Robot Data Generation with Multi-modal and Reasoning LLMs [[arXiv2024]](https://arxiv.org/abs/2410.03645 "2024-10-04") [[Code]](https://github.com/GenSim2/GenSim2) [![GitHub stars](https://img.shields.io/github/stars/GenSim2/GenSim2.svg?style=social&label=Star)](https://github.com/GenSim2/GenSim2) [[Project]](https://gensim2.github.io/) <sup><a href="reference-index.md#ref-132">[132]</a></sup>

- RoboGen: Towards Unleashing Infinite Data for Automated Robot Learning via Generative Simulation [[ICML2024]](https://arxiv.org/abs/2311.01455 "2023-11-02") [[Code]](https://github.com/Genesis-Embodied-AI/RoboGen) [![GitHub stars](https://img.shields.io/github/stars/Genesis-Embodied-AI/RoboGen.svg?style=social&label=Star)](https://github.com/Genesis-Embodied-AI/RoboGen) [[Project]](https://robogen-ai.github.io/) <sup><a href="reference-index.md#ref-8">[8]</a></sup>

- GenSim: Generating Robotic Simulation Tasks via Large Language Models [[ICLR2024]](https://arxiv.org/abs/2310.01361 "2023-10-02") [[Code]](https://github.com/liruiw/GenSim) [![GitHub stars](https://img.shields.io/github/stars/liruiw/GenSim.svg?style=social&label=Star)](https://github.com/liruiw/GenSim) [[Project]](https://gen-sim.github.io/) <sup><a href="reference-index.md#ref-131">[131]</a></sup>

<a id="sec-3-4"></a>

### Environment Generation

- Awomo-SimDataEngine: Agentic Simulation-Ready World Generation [[arXiv2026]](https://arxiv.org/abs/2610.02274 "2026-10-01") <sup><a href="reference-index.md#ref-121">[121]</a></sup>

- ARSTAG: An Agentic Real2Sim2Real System for Task-Specific Robot Data Generation [[arXiv2026]](https://arxiv.org/abs/2609.24563 "2026-09-21") [[Project]](https://boweili666.github.io/ARSTAG/) <sup><a href="reference-index.md#ref-130">[130]</a></sup>

- SRPlatform: An Agentic Pipeline for Natural Language-Driven Robot Simulation Environment Synthesis [[arXiv2026]](https://arxiv.org/abs/2605.14700 "2026-05-14") <sup><a href="reference-index.md#ref-135">[135]</a></sup>

- SimWorld Studio: Automatic Environment Generation with Evolving Coding Agent for Embodied Agent Learning [[arXiv2026]](https://arxiv.org/abs/2605.09423 "2026-05-10") <sup><a href="reference-index.md#ref-136">[136]</a></sup>

<p align="right">(<a href="#top">back to top</a>)</p>

<a id="sec-4"></a>

## Learning and Adaptation Policies

<a id="sec-4-1"></a>

### Policy Learning and Adaptation

<a id="sec-4-1-1"></a>

#### Policy Post-Training

- SmoothRL: Online Reinforcement Learning During Asynchronous Execution [[arXiv2026]](https://arxiv.org/abs/2608.29768 "2026-08-30") <sup><a href="reference-index.md#ref-146">[146]</a></sup>

- Robot Self-Improvement via Human-Video Dynamics Models [[arXiv2026]](https://arxiv.org/abs/2606.21406 "2026-06-19") <sup><a href="reference-index.md#ref-149">[149]</a></sup>

- SARM2: Multi-Task Stage Aware Reward Modeling for Self Improving Robotic Manipulation [[arXiv2026]](https://arxiv.org/abs/2606.10305 "2026-06-09")

- Hi-WM: Human-in-the-World-Model for Scalable Robot Post-Training [[arXiv2026]](https://arxiv.org/abs/2604.21741 "2026-04-23") <sup><a href="reference-index.md#ref-150">[150]</a></sup>

- Large Reward Models: Generalizable Online Robot Reward Generation with Vision-Language Models [[arXiv2026]](https://arxiv.org/abs/2603.16065 "2026-03-17")

- WoVR: World Models as Reliable Simulators for Post-Training VLA Policies with RL [[arXiv2026]](https://arxiv.org/abs/2602.13977 "2026-02-15") <sup><a href="reference-index.md#ref-148">[148]</a></sup>

- RISE: Self-Improving Robot Policy with Compositional World Model [[RSS2026]](https://arxiv.org/abs/2602.11075 "2026-02-11") [[Code]](https://github.com/OpenDriveLab/RISE) [![GitHub stars](https://img.shields.io/github/stars/OpenDriveLab/RISE.svg?style=social&label=Star)](https://github.com/OpenDriveLab/RISE) <sup><a href="reference-index.md#ref-147">[147]</a></sup>

- RoboReward: General-Purpose Vision-Language Reward Models for Robotics [[arXiv2026]](https://arxiv.org/abs/2601.00675 "2026-01-02") <sup><a href="reference-index.md#ref-142">[142]</a></sup>

- EvoVLA: Self-Evolving Vision-Language-Action Model [[arXiv2025]](https://arxiv.org/abs/2511.16166 "2025-11-20") <sup><a href="reference-index.md#ref-144">[144]</a></sup>

- LACY: A Vision-Language Model-based Language-Action Cycle for Self-Improving Robotic Manipulation [[arXiv2025]](https://arxiv.org/abs/2511.02239 "2025-11-04") <sup><a href="reference-index.md#ref-138">[138]</a></sup>

- Self-Improving Vision-Language-Action Models with Data Generation via Residual RL [[ICLR2026]](https://arxiv.org/abs/2511.00091 "2025-10-30")

- RL-100: Performant Robotic Manipulation with Real-World Reinforcement Learning [[Science Robotics 2026]](https://arxiv.org/abs/2510.14830 "2025-10-16") [[Code]](https://github.com/Lei-Kun/RL-100) [![GitHub stars](https://img.shields.io/github/stars/Lei-Kun/RL-100.svg?style=social&label=Star)](https://github.com/Lei-Kun/RL-100) <sup><a href="reference-index.md#ref-140">[140]</a></sup>

- Self-Improving Embodied Foundation Models [[NeurIPS2025]](https://arxiv.org/abs/2509.15155 "2025-09-18") [[Project]](https://self-improving-efms.github.io/) <sup><a href="reference-index.md#ref-143">[143]</a></sup>

- SimpleVLA-RL: Scaling VLA Training via Reinforcement Learning [[ICLR2026]](https://arxiv.org/abs/2509.09674 "2025-09-11") [[Code]](https://github.com/PRIME-RL/SimpleVLA-RL) [![GitHub stars](https://img.shields.io/github/stars/PRIME-RL/SimpleVLA-RL.svg?style=social&label=Star)](https://github.com/PRIME-RL/SimpleVLA-RL) <sup><a href="reference-index.md#ref-139">[139]</a></sup>

- What Matters for Batch Online Reinforcement Learning in Robotics? [[ICLR2026]](https://arxiv.org/abs/2505.08078 "2025-05-12") [[Project]](https://pd-perry.github.io/batch-online-rl/) <sup><a href="reference-index.md#ref-145">[145]</a></sup>

- Autonomous Improvement of Instruction Following Skills via Foundation Models (SOAR) [[CoRL2024]](https://arxiv.org/abs/2407.20635 "2024-07-30") [[Project]](https://soar-autonomous-improvement.github.io/) <sup><a href="reference-index.md#ref-137">[137]</a></sup>

- AutoRT: Embodied Foundation Models for Large Scale Orchestration of Robotic Agents [[arXiv2024]](https://arxiv.org/abs/2401.12963 "2024-01-23")

- Eureka: Human-Level Reward Design via Coding Large Language Models [[ICLR2024]](https://arxiv.org/abs/2310.12931 "2023-10-19") [[Code]](https://github.com/eureka-research/Eureka) [![GitHub stars](https://img.shields.io/github/stars/eureka-research/Eureka.svg?style=social&label=Star)](https://github.com/eureka-research/Eureka) [[Project]](https://eureka-research.github.io/) <sup><a href="reference-index.md#ref-141">[141]</a></sup>

- RoboCat: A Self-Improving Generalist Agent for Robotic Manipulation [[arXiv2023]](https://arxiv.org/abs/2306.11706 "2023-06-20") <sup><a href="reference-index.md#ref-10">[10]</a></sup>

<a id="sec-4-1-2"></a>

#### Test-Time Training and Adaptation

- VANE: Reliable Test-Time Training for Vision-Language-Action Models via Future Visual Representation Prediction [[arXiv2026]](https://arxiv.org/abs/2608.09448 "2026-08-10") [[Code]](https://github.com/MindVLA-Team/VANE) [![GitHub stars](https://img.shields.io/github/stars/MindVLA-Team/VANE.svg?style=social&label=Star)](https://github.com/MindVLA-Team/VANE) [[Project]](https://mindvla-team.github.io/VANE/) <sup><a href="reference-index.md#ref-154">[154]</a></sup>

- RoboTTT: Context Scaling for Robot Policies [[arXiv2026]](https://arxiv.org/abs/2607.15275 "2026-07-16") [[Project]](https://research.nvidia.com/labs/gear/robottt/) <sup><a href="reference-index.md#ref-155">[155]</a></sup>

- Agentic-VLA: Efficient Online Adaptation for Vision-Language-Action Models [[arXiv2026]](https://arxiv.org/abs/2605.22896 "2026-05-21") <sup><a href="reference-index.md#ref-152">[152]</a></sup>

- Test-Time Training for Visual Foresight Vision-Language-Action Models (T3VF) [[arXiv2026]](https://arxiv.org/abs/2605.08215 "2026-05-06") [[Code]](https://github.com/sangwu99/T3VF) [![GitHub stars](https://img.shields.io/github/stars/sangwu99/T3VF.svg?style=social&label=Star)](https://github.com/sangwu99/T3VF) <sup><a href="reference-index.md#ref-153">[153]</a></sup>

- EVOLVE-VLA: Test-Time Training from Environment Feedback for Vision-Language-Action Models [[arXiv2025]](https://arxiv.org/abs/2512.14666 "2025-12-16") <sup><a href="reference-index.md#ref-151">[151]</a></sup>

<a id="sec-4-2"></a>

### Memory, Skill, and Program Learning

<a id="sec-4-2-1"></a>

#### Experience Memory and Knowledge Consolidation

- PhyAgentOS: A Self-Evolving Operating System for Embodied Agents with Decoupled Cognitive Planning and Physical Execution [[arXiv2026]](https://arxiv.org/abs/2607.16636 "2026-07-18") [[Code]](https://github.com/PhyAgentOS/PhyAgentOS-core) [![GitHub stars](https://img.shields.io/github/stars/PhyAgentOS/PhyAgentOS-core.svg?style=social&label=Star)](https://github.com/PhyAgentOS/PhyAgentOS-core) <sup><a href="reference-index.md#ref-7">[7]</a></sup>

- ABot-AgentOS: A General Robotic Agent OS with Lifelong Multi-modal Memory [[arXiv2026]](https://arxiv.org/abs/2607.10350 "2026-07-11") <sup><a href="reference-index.md#ref-159">[159]</a></sup>

- Evolvable Embodied Agent for Robotic Manipulation via Long Short-Term Reflection and Optimization [[arXiv2026]](https://arxiv.org/abs/2604.13533 "2026-04-15") <sup><a href="reference-index.md#ref-157">[157]</a></sup>

- PhysMem: Scaling Test-Time Memory for Embodied Physical Reasoning [[arXiv2026]](https://arxiv.org/abs/2602.20323 "2026-02-23") <sup><a href="reference-index.md#ref-158">[158]</a></sup>

- RoboMemory: A Brain-inspired Multimemory Agentic Framework for Interactive Environmental Learning in Physical Embodied Systems [[arXiv2025]](https://arxiv.org/abs/2508.01415 "2025-08-02") <sup><a href="reference-index.md#ref-156">[156]</a></sup>

<a id="sec-4-2-2"></a>

#### Skill Acquisition and Program Learning

- Explore, Execute, Evolve: A Skill Acquisition and Reuse Loop for Embodied Agents (RoboSkill) [[arXiv2026]](https://arxiv.org/abs/2609.37810 "2026-09-29") <sup><a href="reference-index.md#ref-165">[165]</a></sup>

- HarnessPAI: An Evolving Harness for Physical AI [[arXiv2026]](https://arxiv.org/abs/2609.29166 "2026-09-24") [[Code]](https://github.com/Darwin-Agent/HarnessPAI) [![GitHub stars](https://img.shields.io/github/stars/Darwin-Agent/HarnessPAI.svg?style=social&label=Star)](https://github.com/Darwin-Agent/HarnessPAI) [[Project]](https://darwin-agent.github.io/HarnessPAI/) <sup><a href="reference-index.md#ref-167">[167]</a></sup>

- RACaP: Agentic Reasoning, Acting, and Coding as Policies for Evolvable Robot Learning [[arXiv2026]](https://arxiv.org/abs/2609.29394 "2026-09-24") [[Code]](https://github.com/Robo-Harness/racap) [![GitHub stars](https://img.shields.io/github/stars/Robo-Harness/racap.svg?style=social&label=Star)](https://github.com/Robo-Harness/racap) <sup><a href="reference-index.md#ref-168">[168]</a></sup>

- Teach and Grow: An Agent-Centered Architecture for General Robot Learning [[arXiv2026]](https://arxiv.org/abs/2608.17209 "2026-08-17") [[Code]](https://github.com/IRMVLab/TGL) [![GitHub stars](https://img.shields.io/github/stars/IRMVLab/TGL.svg?style=social&label=Star)](https://github.com/IRMVLab/TGL) <sup><a href="reference-index.md#ref-162">[162]</a></sup>

- Practice Makes Policies: Bootstrapping and Consolidating Robotic Capabilities from Zero Human Demonstrations [[arXiv2026]](https://arxiv.org/abs/2607.26809 "2026-07-29") <sup><a href="reference-index.md#ref-160">[160]</a></sup>

- Zero2Skill: Bootstrapping Robot Skills through Autonomous Data Collection, Training, and Deployment [[arXiv2026]](https://arxiv.org/abs/2607.14047 "2026-07-15") <sup><a href="reference-index.md#ref-161">[161]</a></sup>

- GaP: A Graph-as-Policy Multi-Agent Self-Learning Harness For Variational Automation Tasks [[arXiv2026]](https://arxiv.org/abs/2607.05369 "2026-07-06") <sup><a href="reference-index.md#ref-166">[166]</a></sup>

- Playful Agentic Robot Learning (RATs) [[arXiv2026]](https://arxiv.org/abs/2606.19419 "2026-06-17") [[Code]](https://github.com/Playful-RATs/rats) [![GitHub stars](https://img.shields.io/github/stars/Playful-RATs/rats.svg?style=social&label=Star)](https://github.com/Playful-RATs/rats) [[Project]](https://playful-rats.github.io/) <sup><a href="reference-index.md#ref-163">[163]</a></sup>

- CaP-X: A Framework for Benchmarking and Improving Coding Agents for Robot Manipulation [[ICML2026]](https://arxiv.org/abs/2603.22435 "2026-03-23") [[Code]](https://github.com/capgym/cap-x) [![GitHub stars](https://img.shields.io/github/stars/capgym/cap-x.svg?style=social&label=Star)](https://github.com/capgym/cap-x) <sup><a href="reference-index.md#ref-94">[94]</a></sup>

- Uni-Skill: Building Self-Evolving Skill Repository for Generalizable Robotic Manipulation [[arXiv2026]](https://arxiv.org/abs/2603.02623 "2026-03-03") <sup><a href="reference-index.md#ref-164">[164]</a></sup>

- Code as Policies: Language Model Programs for Embodied Control [[ICRA2023]](https://arxiv.org/abs/2209.07753 "2022-09-16") [[Project]](https://code-as-policies.github.io/) <sup><a href="reference-index.md#ref-79">[79]</a></sup>

<a id="sec-4-3"></a>

### Continual and Lifelong Robot Learning

<a id="sec-4-3-1"></a>

#### Continual Reinforcement Learning

- Towards Long-Lived Robots: Continual Learning VLA Models via Reinforcement Fine-Tuning [[arXiv2026]](https://arxiv.org/abs/2602.10503 "2026-02-11") [[Project]](https://yuan-liu-lifelong-rft.github.io/) <sup><a href="reference-index.md#ref-170">[170]</a></sup>

- CRL-VLA: Continual Vision-Language-Action Learning [[arXiv2026]](https://arxiv.org/abs/2602.03445 "2026-02-03") <sup><a href="reference-index.md#ref-11">[11]</a></sup>

- Continuously Improving Mobile Manipulation with Autonomous Real-World RL [[CoRL2024]](https://arxiv.org/abs/2409.20568 "2024-09-30") [[Project]](https://continual-mobile-manip.github.io/) <sup><a href="reference-index.md#ref-169">[169]</a></sup>

<a id="sec-4-3-2"></a>

#### Capability Retention and Cross-Task Transfer

- Towards Human-like Physical Intelligence: Lifelong Vision-Language-Action Learning for Robotic Manipulation [[arXiv2026]](https://arxiv.org/abs/2607.14852 "2026-07-16") <sup><a href="reference-index.md#ref-12">[12]</a></sup>

- RECALL: Recovery Experience Collection for Active Lifelong Learning in Vision-Language-Action Models [[arXiv2026]](https://arxiv.org/abs/2606.23617 "2026-06-22") <sup><a href="reference-index.md#ref-174">[174]</a></sup>

- PHASER: Phase-Aware and Semantic Experience Replay for Vision-Language-Action Models [[arXiv2026]](https://arxiv.org/abs/2606.03598 "2026-06-02") <sup><a href="reference-index.md#ref-173">[173]</a></sup>

- Can Vision-Language-Action Models Learn from Real-World Data Continually without Forgetting? [[arXiv2026]](https://arxiv.org/abs/2605.26820 "2026-05-26") <sup><a href="reference-index.md#ref-172">[172]</a></sup>

- Learning While Deploying: Fleet-Scale Reinforcement Learning for Generalist Robot Policies [[arXiv2026]](https://arxiv.org/abs/2605.00416 "2026-05-01") <sup><a href="reference-index.md#ref-23">[23]</a></sup>

- Pretrained Vision-Language-Action Models are Surprisingly Resistant to Forgetting in Continual Learning [[arXiv2026]](https://arxiv.org/abs/2603.03818 "2026-03-04") [[Project]](https://ut-austin-rpl.github.io/continual-vla/) <sup><a href="reference-index.md#ref-171">[171]</a></sup>

- CLARE: Continual Learning for Vision-Language-Action Models via Autonomous Adapter Routing and Expansion [[RA-L2026]](https://arxiv.org/abs/2601.09512 "2026-01-14") [[Code]](https://github.com/learnsyslab/clare) [![GitHub stars](https://img.shields.io/github/stars/learnsyslab/clare.svg?style=social&label=Star)](https://github.com/learnsyslab/clare) [[Project]](https://tum-lsy.github.io/clare/) <sup><a href="reference-index.md#ref-176">[176]</a></sup>

- Continually Evolving Skill Knowledge in Vision Language Action Model (Stellar VLA) [[arXiv2025]](https://arxiv.org/abs/2511.18085 "2025-11-22") [[Project]](https://stellarvla.github.io/)

- T2S: Tokenized Skill Scaling for Lifelong Imitation Learning [[arXiv2025]](https://arxiv.org/abs/2508.01167 "2025-08-02")

- Continual Reinforcement Learning by Planning with Online World Models [[arXiv2025]](https://arxiv.org/abs/2507.09177 "2025-07-12") <sup><a href="reference-index.md#ref-177">[177]</a></sup>

- Dynamic Mixture of Progressive Parameter-Efficient Expert Library for Lifelong Robot Learning (DMPEL) [[arXiv2025]](https://arxiv.org/abs/2506.05985 "2025-06-06") [[Code]](https://github.com/HarryLui98/DMPEL) [![GitHub stars](https://img.shields.io/github/stars/HarryLui98/DMPEL.svg?style=social&label=Star)](https://github.com/HarryLui98/DMPEL) <sup><a href="reference-index.md#ref-175">[175]</a></sup>

- Preserving and Combining Knowledge in Robotic Lifelong Reinforcement Learning (LEGION) [[Nature Machine Intelligence 2025]](https://www.nature.com/articles/s42256-025-00983-2 "2025-02-05") [[Code]](https://github.com/Ghiara/LEGION) [![GitHub stars](https://img.shields.io/github/stars/Ghiara/LEGION.svg?style=social&label=Star)](https://github.com/Ghiara/LEGION) [[Project]](https://ghiara.github.io/LEGION/)

- Multi-Task Interactive Robot Fleet Learning with Visual World Models (Sirius-Fleet) [[CoRL2024]](https://arxiv.org/abs/2410.22689 "2024-10-30") [[Code]](https://github.com/UT-Austin-RPL/sirius-fleet) [![GitHub stars](https://img.shields.io/github/stars/UT-Austin-RPL/sirius-fleet.svg?style=social&label=Star)](https://github.com/UT-Austin-RPL/sirius-fleet) [[Project]](https://ut-austin-rpl.github.io/sirius-fleet/)

<p align="right">(<a href="#top">back to top</a>)</p>

<a id="sec-5"></a>

## Toward Recursive Self-Improvement

[Table II](robotic-self-improvement.md) · [PDF](docs/robotic-self-improvement.pdf)

<a id="sec-5-1"></a>

### A Unified Framework for Self-Improvement

- Toward Recursive Self-Improvement in Physical AI [[arXiv2026]](https://arxiv.org/abs/2610.29677 "2026-10-21") <sup><a href="reference-index.md#ref-14">[14]</a></sup>

- The Last AI Built by Humans: Toward Genuine Recursive Self-Improvement [[arXiv2026]](https://arxiv.org/abs/2609.11873 "2026-09-10") <sup><a href="reference-index.md#ref-13">[13]</a></sup>

<a id="sec-5-2"></a>

### R1 · Evolution of Embodied Capabilities

- GigaEvo-Robotics: From Failed Rollouts to Reusable Skills for Long-Horizon Tasks in Simulation and on Real Robots [[arXiv2026]](https://arxiv.org/abs/2612.02290 "2026-12-01") <sup><a href="reference-index.md#ref-187">[187]</a></sup>

- RoboEvo2: Recursive Robot Self-Improvement via Harness-Policy Co-Evolution [[arXiv2026]](https://arxiv.org/abs/2611.34675 "2026-11-25") <sup><a href="reference-index.md#ref-186">[186]</a></sup>

- ESI: An Embodied Self-Improvement Flywheel for LLMVLA Agents [[arXiv2026]](https://arxiv.org/abs/2611.18176 "2026-11-13") <sup><a href="reference-index.md#ref-185">[185]</a></sup>

- ReSkill: Selective Self-Improvement for Robot Manipulation [[arXiv2026]](https://arxiv.org/abs/2611.10510 "2026-11-07") <sup><a href="reference-index.md#ref-179">[179]</a></sup>

- TinyAstral: Transferring Self-Evolving Harnesses to Tiny Generalist Manipulation Agents [[arXiv2026]](https://arxiv.org/abs/2610.41216 "2026-10-30") <sup><a href="reference-index.md#ref-204">[204]</a></sup>

- Learning to Compose: Recursive Self-Improvement of Shared Executable Stacks for Zero-Shot Long-Horizon Robot Manipulation (Recursia) [[arXiv2026]](https://arxiv.org/abs/2610.24464 "2026-10-17") <sup><a href="reference-index.md#ref-184">[184]</a></sup>

- AdaRSI: On-Demand Recursive Self-Improvement for Embodied Agents [[arXiv2026]](https://arxiv.org/abs/2610.20474 "2026-10-14") <sup><a href="reference-index.md#ref-183">[183]</a></sup>

- RoboRSI: Stable, efficient, and reusable robot self-evolution in complex real-world environments [[arXiv2026]](https://arxiv.org/abs/2610.12424 "2026-10-08") [[Code]](https://github.com/OpenSenseNova/SenseNova-RoboRSI) [![GitHub stars](https://img.shields.io/github/stars/OpenSenseNova/SenseNova-RoboRSI.svg?style=social&label=Star)](https://github.com/OpenSenseNova/SenseNova-RoboRSI) <sup><a href="reference-index.md#ref-16">[16]</a></sup>

- Co-Evolving Robot Orchestrators and Policies through Deployment (Robo-COP) [[arXiv2026]](https://arxiv.org/abs/2610.09228 "2026-10-06") <sup><a href="reference-index.md#ref-182">[182]</a></sup>

- Reconstruct, Practice, Go Real: Guided Self-Improvement for Embodied Agents (RPG) [[arXiv2026]](https://arxiv.org/abs/2610.02204 "2026-10-01") [[Project]](https://rpg-robot.github.io/) <sup><a href="reference-index.md#ref-180">[180]</a></sup>

- Zetta ζ: An Efficient Closed-Loop Embodied Harness for Self-Evolving Physical Intelligence [[arXiv2026]](https://arxiv.org/abs/2608.16590 "2026-08-17") [[Code]](https://github.com/air-embodied-brain/Zetta-Embodiment) [![GitHub stars](https://img.shields.io/github/stars/air-embodied-brain/Zetta-Embodiment.svg?style=social&label=Star)](https://github.com/air-embodied-brain/Zetta-Embodiment) [[Project]](https://air-embodied-brain.github.io/zetta/) <sup><a href="reference-index.md#ref-202">[202]</a></sup>

- ASPIRE: Agentic /Skills Discovery for Robotics [[arXiv2026]](https://arxiv.org/abs/2607.00272 "2026-06-30") <sup><a href="reference-index.md#ref-181">[181]</a></sup>

- RHO: Your Coding Agent is Secretly a Roboticist [[arXiv2026]](https://arxiv.org/abs/2606.16458 "2026-06-15") [[Project]](https://rho-robotics.github.io/) <sup><a href="reference-index.md#ref-201">[201]</a></sup>

- EmbodiSkill: Skill-Aware Reflection for Self-Evolving Embodied Agents [[arXiv2026]](https://arxiv.org/abs/2605.10332 "2026-05-11") <sup><a href="reference-index.md#ref-178">[178]</a></sup>

<a id="sec-5-3"></a>

### R2 · Evolution of Learning Experience

- LoopEngine: Recursive Self-Improvement of Generalist Robot Policies from Deployment Rollouts [[arXiv2026]](https://arxiv.org/abs/2612.06147 "2026-12-03") <sup><a href="reference-index.md#ref-196">[196]</a></sup>

- RESET: One Demonstration, One Verified World, Self-Improved Skills Across Embodiments [[arXiv2026]](https://arxiv.org/abs/2611.31894 "2026-11-24") <sup><a href="reference-index.md#ref-195">[195]</a></sup>

- Real2Worlds2Real: Scaling Self-Improving Agentic Real2Sim2Real for Robot Manipulation [[arXiv2026]](https://arxiv.org/abs/2611.31098 "2026-11-23") <sup><a href="reference-index.md#ref-194">[194]</a></sup>

- Agentic-Teacher: An Agentic Data Engine for Failure-Driven VLA Post-Training [[arXiv2026]](https://arxiv.org/abs/2611.17394 "2026-11-12") <sup><a href="reference-index.md#ref-193">[193]</a></sup>

- RoboACE: Adversarial Co-Evolution for Robot Self-Improvement [[arXiv2026]](https://arxiv.org/abs/2611.13034 "2026-11-09") <sup><a href="reference-index.md#ref-192">[192]</a></sup>

- LoopWAM: Closed-Loop Generalist Policy Improvement from Deployment Rollouts [[arXiv2026]](https://arxiv.org/abs/2610.18873 "2026-10-13") <sup><a href="reference-index.md#ref-191">[191]</a></sup>

- EmbodiRSI: Recursive Self-Improvement for Data-Efficient Robot Adaptation [[arXiv2026]](https://arxiv.org/abs/2609.38905 "2026-09-30") <sup><a href="reference-index.md#ref-190">[190]</a></sup>

- SEES: A Self-Evolving Embodied System via Failure-Guided VLA Policy Adaptation [[arXiv2026]](https://arxiv.org/abs/2609.32698 "2026-09-26") <sup><a href="reference-index.md#ref-189">[189]</a></sup>

- Motus2: A Self-Evolving General World Model for Dexterous Manipulation [[arXiv2026]](https://arxiv.org/abs/2608.30237 "2026-08-31") [[Code]](https://github.com/shengshu-ai/Motus2) [![GitHub stars](https://img.shields.io/github/stars/shengshu-ai/Motus2.svg?style=social&label=Star)](https://github.com/shengshu-ai/Motus2) [[Project]](https://motus-robotics.github.io/motus2/) <sup><a href="reference-index.md#ref-3">[3]</a></sup>

- Agentic-VLA: Efficient Online Adaptation for Vision-Language-Action Models [[arXiv2026]](https://arxiv.org/abs/2605.22896 "2026-05-21") <sup><a href="reference-index.md#ref-152">[152]</a></sup>

- RoboEvolve: Co-Evolving Planner-Simulator for Robotic Manipulation with Limited Data [[arXiv2026]](https://arxiv.org/abs/2605.13775 "2026-05-13") <sup><a href="reference-index.md#ref-188">[188]</a></sup>

- SimWorld Studio: Automatic Environment Generation with Evolving Coding Agent for Embodied Agent Learning [[arXiv2026]](https://arxiv.org/abs/2605.09423 "2026-05-10") <sup><a href="reference-index.md#ref-136">[136]</a></sup>

- RoboClaw: An Agentic Framework for Scalable Long-Horizon Robotic Tasks [[arXiv2026]](https://arxiv.org/abs/2603.11558 "2026-03-12") <sup><a href="reference-index.md#ref-205">[205]</a></sup>

- VLAW: Iterative Co-Improvement of Vision-Language-Action Policy and World Model [[arXiv2026]](https://arxiv.org/abs/2602.12063 "2026-02-12") <sup><a href="reference-index.md#ref-207">[207]</a></sup>

- WorldVLA-Loop: Closed-Loop Learning of Video World Model and VLA Policy [[arXiv2026]](https://arxiv.org/abs/2602.06508 "2026-02-06") <sup><a href="reference-index.md#ref-208">[208]</a></sup>

- Reflection-Based Task Adaptation for Self-Improving VLA [[arXiv2025]](https://arxiv.org/abs/2510.12710 "2025-10-14") <sup><a href="reference-index.md#ref-209">[209]</a></sup>

- EnvGen: Generating and Adapting Environments via LLMs for Training Embodied Agents [[arXiv2024]](https://arxiv.org/abs/2403.12014 "2024-03-18")

<a id="sec-5-4"></a>

### R3 · Evolution of Improvement Mechanisms

- Waiting for Gödel: Do Self-Improving Agents Improve at Improving? [[arXiv2026]](https://arxiv.org/abs/2612.06167 "2026-12-03") <sup><a href="reference-index.md#ref-215">[215]</a></sup>

- LabApprentice: Towards Harness-Level Recursive Self-Improvement for Wetlab Robotics [[arXiv2026]](https://arxiv.org/abs/2611.40568 "2026-11-30") <sup><a href="reference-index.md#ref-218">[218]</a></sup>

- Grounded Recursive Self-Improvement of Robot Agents [[arXiv2026]](https://arxiv.org/abs/2611.39595 "2026-11-29") <sup><a href="reference-index.md#ref-200">[200]</a></sup>

- A Controlled Study of Models, Skills, Feedback, and Curriculum in Agentic Robotics [[arXiv2026]](https://arxiv.org/abs/2611.09030 "2026-11-06") <sup><a href="reference-index.md#ref-211">[211]</a></sup>

- Flex-RSI: Benchmarking Recursive Self-Improvement of Frontier Agents [[arXiv2026]](https://arxiv.org/abs/2611.08946 "2026-11-06") <sup><a href="reference-index.md#ref-212">[212]</a></sup>

- Learning the Task or Learning the Verifier? Rethinking Criteria Exposure in Embodied Self-Improvement [[arXiv2026]](https://arxiv.org/abs/2611.08318 "2026-11-05") <sup><a href="reference-index.md#ref-216">[216]</a></sup>

- Where Is Physical RSI Capability From? An Observational Scaling Law of LLM-as-Policy (PhysRSI-eval) [[arXiv2026]](https://arxiv.org/abs/2610.26848 "2026-10-19") <sup><a href="reference-index.md#ref-213">[213]</a></sup>

- Compile Once, Run Cheap: Frozen, Portable Skills for Embodied Agents, and What Recursive Self-Improvement Adds (Skill-RSI) [[arXiv2026]](https://arxiv.org/abs/2610.25114 "2026-10-18") <sup><a href="reference-index.md#ref-214">[214]</a></sup>

- SEAR: Self-Evolving Agentic Robotics [[arXiv2026]](https://arxiv.org/abs/2610.18792 "2026-10-13") [[Code]](https://github.com/Self-Evolving-Agentic-Robotics/SEAR) [![GitHub stars](https://img.shields.io/github/stars/Self-Evolving-Agentic-Robotics/SEAR.svg?style=social&label=Star)](https://github.com/Self-Evolving-Agentic-Robotics/SEAR) <sup><a href="reference-index.md#ref-26">[26]</a></sup>

- EmbodiedRSI: Active Continual Robot Learning Through Hypothesis-Guided Co-Evolution [[arXiv2026]](https://arxiv.org/abs/2610.10498 "2026-10-07") <sup><a href="reference-index.md#ref-27">[27]</a></sup>

- PhysEvo: Astra Can Act, Let It [[arXiv2026]](https://arxiv.org/abs/2610.08995 "2026-10-06") <sup><a href="reference-index.md#ref-199">[199]</a></sup>

- What Stops Recursive Self-Improvement in Robotics? Lessons from 123 Rounds of Agentic Skill Discovery [[arXiv2026]](https://arxiv.org/abs/2609.31760 "2026-09-23") <sup><a href="reference-index.md#ref-219">[219]</a></sup>

- PRACTICE: From Experience to Expertise in Self-Evolving Embodied Agents [[arXiv2026]](https://arxiv.org/abs/2608.30760 "2026-08-31") <sup><a href="reference-index.md#ref-198">[198]</a></sup>

- PhyAgentOS: A Self-Evolving Operating System for Embodied Agents with Decoupled Cognitive Planning and Physical Execution [[arXiv2026]](https://arxiv.org/abs/2607.16636 "2026-07-18") [[Code]](https://github.com/PhyAgentOS/PhyAgentOS-core) [![GitHub stars](https://img.shields.io/github/stars/PhyAgentOS/PhyAgentOS-core.svg?style=social&label=Star)](https://github.com/PhyAgentOS/PhyAgentOS-core) <sup><a href="reference-index.md#ref-7">[7]</a></sup>

- GigaWorld-Policy-0.5: A Faster and Stronger WAM Empowered by AutoResearch [[arXiv2026]](https://arxiv.org/abs/2607.13960 "2026-07-15") [[Code]](https://github.com/open-gigaai/giga-world-policy) [![GitHub stars](https://img.shields.io/github/stars/open-gigaai/giga-world-policy.svg?style=social&label=Star)](https://github.com/open-gigaai/giga-world-policy) [[Project]](https://open-gigaai.github.io/giga-world-policy/) <sup><a href="reference-index.md#ref-69">[69]</a></sup>

- ENPIRE: Agentic Robot Policy Self-Improvement in the Real World [[arXiv2026]](https://arxiv.org/abs/2606.19980 "2026-06-18") <sup><a href="reference-index.md#ref-17">[17]</a></sup>

- Visual Verification Enables Inference-time Steering and Autonomous Policy Improvement (VERITAS) [[RSS2026]](https://arxiv.org/abs/2606.18247 "2026-06-16") [[Code]](https://github.com/princeton-prism/veritas) [![GitHub stars](https://img.shields.io/github/stars/princeton-prism/veritas.svg?style=social&label=Star)](https://github.com/princeton-prism/veritas) [[Project]](https://veritas-improvement.github.io/) <sup><a href="reference-index.md#ref-217">[217]</a></sup>

- HARBOR: A Harness Framework for Agentic Robot Reinforcement Learning [[arXiv2026]](https://arxiv.org/abs/2606.08610 "2026-06-07") [[Code]](https://github.com/supersglzc/harbor-rl) [![GitHub stars](https://img.shields.io/github/stars/supersglzc/harbor-rl.svg?style=social&label=Star)](https://github.com/supersglzc/harbor-rl) [[Project]](https://supersglzc.github.io/harbor-rl/guide/) <sup><a href="reference-index.md#ref-197">[197]</a></sup>

<p align="right">(<a href="#top">back to top</a>)</p>

<a id="sec-6-1"></a>

## Benchmarks and Evaluation Protocols

<a id="sec-6-1-1"></a>

### Manipulation Capabilities

- RoboTwin 2.0: A Scalable Data Generator and Benchmark with Strong Domain Randomization for Robust Bimanual Robotic Manipulation [[ICML2026]](https://arxiv.org/abs/2506.18088 "2025-06-22") [[Code]](https://github.com/RoboTwin-Platform/RoboTwin) [![GitHub stars](https://img.shields.io/github/stars/RoboTwin-Platform/RoboTwin.svg?style=social&label=Star)](https://github.com/RoboTwin-Platform/RoboTwin) [[Project]](https://robotwin-platform.github.io/) <sup><a href="reference-index.md#ref-222">[222]</a></sup>

- Demonstrating GPU Parallelized Robot Simulation and Rendering for Generalizable Embodied AI with ManiSkill3 [[RSS2025]](https://www.roboticsproceedings.org/rss21/p021.html "2025-06-21") [[Code]](https://github.com/mani-skill/ManiSkill) [![GitHub stars](https://img.shields.io/github/stars/mani-skill/ManiSkill.svg?style=social&label=Star)](https://github.com/mani-skill/ManiSkill) <sup><a href="reference-index.md#ref-221">[221]</a></sup>

- LIBERO: Benchmarking Knowledge Transfer for Lifelong Robot Learning [[NeurIPS2023]](https://arxiv.org/abs/2306.03310 "2023-06-05") [[Code]](https://github.com/Lifelong-Robot-Learning/LIBERO) [![GitHub stars](https://img.shields.io/github/stars/Lifelong-Robot-Learning/LIBERO.svg?style=social&label=Star)](https://github.com/Lifelong-Robot-Learning/LIBERO) <sup><a href="reference-index.md#ref-25">[25]</a></sup>

- CALVIN: A Benchmark for Language-Conditioned Policy Learning for Long-Horizon Robot Manipulation Tasks [[RA-L2022]](https://arxiv.org/abs/2112.03227 "2021-12-06") [[Code]](https://github.com/mees/calvin) [![GitHub stars](https://img.shields.io/github/stars/mees/calvin.svg?style=social&label=Star)](https://github.com/mees/calvin) <sup><a href="reference-index.md#ref-24">[24]</a></sup>

- RLBench: The Robot Learning Benchmark & Learning Environment [[RA-L2020]](https://arxiv.org/abs/1909.12271 "2019-09-26") [[Code]](https://github.com/stepjam/RLBench) [![GitHub stars](https://img.shields.io/github/stars/stepjam/RLBench.svg?style=social&label=Star)](https://github.com/stepjam/RLBench) <sup><a href="reference-index.md#ref-220">[220]</a></sup>

<a id="sec-6-1-2"></a>

### Generalization and Robustness

- RobotWorld: Benchmarking Multimodal Agents for Robot Use Across Diverse Tasks and Embodiments [[arXiv2026]](https://arxiv.org/abs/2610.10409 "2026-10-07") <sup><a href="reference-index.md#ref-225">[225]</a></sup>

- RoboDojo: A Unified Sim-and-Real Benchmark for Comprehensive Evaluation of Generalist Robot Manipulation Policies [[arXiv2026]](https://arxiv.org/abs/2607.04434 "2026-07-05") [[Code]](https://github.com/RoboDojo-Benchmark/RoboDojo) [![GitHub stars](https://img.shields.io/github/stars/RoboDojo-Benchmark/RoboDojo.svg?style=social&label=Star)](https://github.com/RoboDojo-Benchmark/RoboDojo) [[Project]](https://robodojo-benchmark.com/) <sup><a href="reference-index.md#ref-228">[228]</a></sup>

- Colosseum V2: Benchmarking Generalization for Vision-Language-Action Models [[RA-L2026]](https://arxiv.org/abs/2605.27759 "2026-05-26") [[Project]](https://colosseum-v2.github.io/) <sup><a href="reference-index.md#ref-226">[226]</a></sup>

- RoboCasa365: A Large-Scale Simulation Framework for Training and Benchmarking Generalist Robots [[ICLR2026]](https://arxiv.org/abs/2603.04356 "2026-03-04") [[Code]](https://github.com/robocasa/robocasa) [![GitHub stars](https://img.shields.io/github/stars/robocasa/robocasa.svg?style=social&label=Star)](https://github.com/robocasa/robocasa) <sup><a href="reference-index.md#ref-223">[223]</a></sup>

- Evaluating Real-World Robot Manipulation Policies in Simulation (SimplerEnv) [[CoRL2024]](https://arxiv.org/abs/2405.05941 "2024-05-09") [[Code]](https://github.com/simpler-env/SimplerEnv) [![GitHub stars](https://img.shields.io/github/stars/simpler-env/SimplerEnv.svg?style=social&label=Star)](https://github.com/simpler-env/SimplerEnv) <sup><a href="reference-index.md#ref-227">[227]</a></sup>

- BEHAVIOR-1K: A Benchmark for Embodied AI with 1,000 Everyday Activities and Realistic Simulation [[CoRL2022]](https://proceedings.mlr.press/v205/li23a.html "2023-03-06") [[Code]](https://github.com/StanfordVL/BEHAVIOR-1K) [![GitHub stars](https://img.shields.io/github/stars/StanfordVL/BEHAVIOR-1K.svg?style=social&label=Star)](https://github.com/StanfordVL/BEHAVIOR-1K) <sup><a href="reference-index.md#ref-224">[224]</a></sup>

<a id="sec-6-1-3"></a>

### Agentic Execution and Recovery

- LIBERO-RECOVER: Beyond Task Success Towards Failure Recovery in Robotic Manipulation Models [[arXiv2026]](https://arxiv.org/abs/2609.05178 "2026-09-04") [[Project]](https://liulin815.github.io/LIBERO-Recovery/) <sup><a href="reference-index.md#ref-232">[232]</a></sup>

- CaP-X: A Framework for Benchmarking and Improving Coding Agents for Robot Manipulation [[ICML2026]](https://arxiv.org/abs/2603.22435 "2026-03-23") [[Code]](https://github.com/capgym/cap-x) [![GitHub stars](https://img.shields.io/github/stars/capgym/cap-x.svg?style=social&label=Star)](https://github.com/capgym/cap-x) <sup><a href="reference-index.md#ref-94">[94]</a></sup>

- RMBench: Memory-Dependent Robotic Manipulation Benchmark with Insights into Policy Design [[arXiv2026]](https://arxiv.org/abs/2603.01229 "2026-03-01") [[Code]](https://github.com/RoboTwin-Platform/RMBench) [![GitHub stars](https://img.shields.io/github/stars/RoboTwin-Platform/RMBench.svg?style=social&label=Star)](https://github.com/RoboTwin-Platform/RMBench) [[Project]](https://rmbench.github.io/) <sup><a href="reference-index.md#ref-231">[231]</a></sup>

- EmbodiedBench: Comprehensive Benchmarking Multi-modal Large Language Models for Vision-Driven Embodied Agents [[ICML2025]](https://arxiv.org/abs/2502.09560 "2025-02-13") [[Code]](https://github.com/EmbodiedBench/EmbodiedBench) [![GitHub stars](https://img.shields.io/github/stars/EmbodiedBench/EmbodiedBench.svg?style=social&label=Star)](https://github.com/EmbodiedBench/EmbodiedBench) [[Project]](https://embodiedbench.github.io/) <sup><a href="reference-index.md#ref-230">[230]</a></sup>

- VLABench: A Large-Scale Benchmark for Language-Conditioned Robotics Manipulation with Long-Horizon Reasoning Tasks [[ICCV2025]](https://arxiv.org/abs/2412.18194 "2024-12-24") [[Code]](https://github.com/OpenMOSS/VLABench) [![GitHub stars](https://img.shields.io/github/stars/OpenMOSS/VLABench.svg?style=social&label=Star)](https://github.com/OpenMOSS/VLABench) [[Project]](https://vlabench.github.io/) <sup><a href="reference-index.md#ref-229">[229]</a></sup>

<a id="sec-6-1-4"></a>

### Continual Learning and Self-Improvement

- SEAR: Self-Evolving Agentic Robotics [[arXiv2026]](https://arxiv.org/abs/2610.18792 "2026-10-13") [[Code]](https://github.com/Self-Evolving-Agentic-Robotics/SEAR) [![GitHub stars](https://img.shields.io/github/stars/Self-Evolving-Agentic-Robotics/SEAR.svg?style=social&label=Star)](https://github.com/Self-Evolving-Agentic-Robotics/SEAR) <sup><a href="reference-index.md#ref-26">[26]</a></sup>

- EmbodiedCLBench: Evaluating Continual Learning for Self-Evolving Embodied Agents [[arXiv2026]](https://arxiv.org/abs/2610.13021 "2026-10-09") [[Code]](https://github.com/PKU-VaLuE-Lab/EmbodiedCLBench) [![GitHub stars](https://img.shields.io/github/stars/PKU-VaLuE-Lab/EmbodiedCLBench.svg?style=social&label=Star)](https://github.com/PKU-VaLuE-Lab/EmbodiedCLBench) [[Project]](https://pku-value-lab.github.io/EmbodiedCLBench-homepage/) <sup><a href="reference-index.md#ref-233">[233]</a></sup>

<p align="right">(<a href="#top">back to top</a>)</p>

<a id="sec-6-2"></a>

## Open Challenges and Future Directions

<a id="sec-6-2-1"></a>

### Open Challenges

- RoboHarness: Memory-Driven Orchestration of Heterogeneous Robot Policies for Long-Horizon Planning [[arXiv2026]](https://arxiv.org/abs/2607.18060 "2026-07-20") <sup><a href="reference-index.md#ref-31">[31]</a></sup>

- Towards Human-like Physical Intelligence: Lifelong Vision-Language-Action Learning for Robotic Manipulation [[arXiv2026]](https://arxiv.org/abs/2607.14852 "2026-07-16") <sup><a href="reference-index.md#ref-12">[12]</a></sup>

- CRL-VLA: Continual Vision-Language-Action Learning [[arXiv2026]](https://arxiv.org/abs/2602.03445 "2026-02-03") <sup><a href="reference-index.md#ref-11">[11]</a></sup>

- π∗0.6: a VLA That Learns From Experience [[arXiv2025]](https://arxiv.org/abs/2511.14759 "2025-11-18") <sup><a href="reference-index.md#ref-15">[15]</a></sup>

<a id="sec-6-2-2"></a>

### Future Directions

- AutoRT: Embodied Foundation Models for Large Scale Orchestration of Robotic Agents [[arXiv2024]](https://arxiv.org/abs/2401.12963 "2024-01-23")

<p align="right">(<a href="#top">back to top</a>)</p>

<a id="sec-6-3"></a>

## Discussion: From Robot-Use Agents to Physical RSI

- RUA-RSI: Robot-Use Agents That Build Worlds to Recursively Improve Themselves [[arXiv2026]](https://arxiv.org/abs/2612.43061 "2026-12-26") [[Code]](https://github.com/RUA-RSI/RUA-RSI) [![GitHub stars](https://img.shields.io/github/stars/RUA-RSI/RUA-RSI.svg?style=social&label=Star)](https://github.com/RUA-RSI/RUA-RSI) [[Project]](https://rua-rsi.github.io/)

- RUA-Arena: Benchmarking Recursive Self-Improvement for Robot-Use Agents [[arXiv2026]](https://arxiv.org/abs/2612.37516 "2026-12-22") [[Code]](https://github.com/xwzhang221/RUA-Arena) [![GitHub stars](https://img.shields.io/github/stars/xwzhang221/RUA-Arena.svg?style=social&label=Star)](https://github.com/xwzhang221/RUA-Arena) [[Project]](https://xwzhang221.github.io/RUA-Arena/)

- Scaling Unattended Evolution of Robot-Use Agents in the Real World (COHERE) [[arXiv2026]](https://arxiv.org/abs/2612.27471 "2026-12-16") [[Project]](https://hydrofoooil.github.io/COHERE/)

- RUABench: A Real-Time Dynamic Manipulation Benchmark for Robot-Use Agents [[arXiv2026]](https://arxiv.org/abs/2612.25287 "2026-12-15") [[Code]](https://github.com/RLinf/RUABench) [![GitHub stars](https://img.shields.io/github/stars/RLinf/RUABench.svg?style=social&label=Star)](https://github.com/RLinf/RUABench) [[Project]](https://ruabench.github.io/)

- Robot Daily Exam: Benchmarking Self-Improving Robot-Use Agents in Daily Work [[arXiv2026]](https://arxiv.org/abs/2612.15352 "2026-12-09") [[Code]](https://github.com/tapeo-ai/robot-daily-exam) [![GitHub stars](https://img.shields.io/github/stars/tapeo-ai/robot-daily-exam.svg?style=social&label=Star)](https://github.com/tapeo-ai/robot-daily-exam) [[Project]](https://www.robot-daily-exam.com/)

- Robota-RSI: Toward Unified Harness Pre-Training, Consolidation, and Post-Training for Robot-Use Agents [[arXiv2026]](https://arxiv.org/abs/2612.13193 "2026-12-08") [[Project]](https://robota-ai.github.io/robota-rsi/)

<p align="right">(<a href="#top">back to top</a>)</p>


<a id="online"></a>

## Technical Blogs, News & Project Releases

- Physical RSI 1.0: Recursive Self-Harness for Scaling Embodied Skills [[Project release · 2026-10-04]](https://github.com/PhysicalRSI/PhysicalRSI "2026-10-04") <sup><a href="reference-index.md#ref-203">[203]</a></sup>

- GenRobot Helps Simate Top the RoboDojo Embodied Intelligence Benchmark [[News · 2026-09-28]](https://auto.gasgoo.com/news/202609/28I70473383C601.shtml "2026-09-28") <sup><a href="reference-index.md#ref-210">[210]</a></sup>

- Beyond More Tasks: Axis Is Building a Composable Library of Robotic Capabilities [[Technical blog · 2026-09-25]](https://axisrobotics.ai/blogs/blog/beyond-more-tasks-axis-is-building-a-composable-library-of-robotic-capabilities "2026-09-25") <sup><a href="reference-index.md#ref-206">[206]</a></sup>

- Gemini Robotics ER 2 [[Technical blog · 2026-07-30]](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-robotics-er-2/ "2026-07-30") [[Project]](https://deepmind.google/models/gemini-robotics/embodied-reasoning/)

<p align="right">(<a href="#top">back to top</a>)</p>

[Home](README.md#paper-collection) · [Reference Index](reference-index.md)
