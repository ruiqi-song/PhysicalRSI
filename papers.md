<a id="top"></a>

# Paper Collection

An **OpenSpace Lab** collection accompanying [Agentic Embodied AI: Towards Recursive Self-Improvement of Physical Intelligence](./docs/survey.pdf).

The collection covers all **252 references** in the survey and follows its model, data, learning, self-improvement, evaluation, and future-direction themes. Section labels map topics to the manuscript. A reference may appear in more than one topic. Entries are ordered by the cited publication or release year, newest first. Technical material, project releases, and media reports are labeled separately from research papers.

- [Survey](#survey)
- [Vision-Language-Action Models](#vision-language-action-models)
  - [Action Tokenization and Autoregressive Modeling](#action-tokenization-and-autoregressive-modeling)
  - [Diffusion and Flow-Based Action Modeling](#diffusion-and-flow-based-action-modeling)
  - [Latent Action Learning and Transfer](#latent-action-learning-and-transfer)
  - [Reasoning-Augmented Action Modeling](#reasoning-augmented-action-modeling)
- [World Action Models](#world-action-models)
  - [Predictive Representation Learning for Control](#predictive-representation-learning-for-control)
  - [Joint World-Action Modeling](#joint-world-action-modeling)
  - [Efficient World-Action Inference](#efficient-world-action-inference)
  - [Model-Based Planning and Action Evaluation](#model-based-planning-and-action-evaluation)
- [Agentic Models and Architectures](#agentic-models-and-architectures)
  - [Integrated Reasoning-Action Models](#integrated-reasoning-action-models)
  - [Agent Control via Robot Interfaces](#agent-control-via-robot-interfaces)
  - [Hierarchical Agent-Policy Architectures](#hierarchical-agent-policy-architectures)
  - [Shared Execution Mechanisms (Cross-Cutting)](#shared-execution-mechanisms-cross-cutting)
- [Agentic Data Engines](#agentic-data-engines)
  - [Asset Generation](#asset-generation)
  - [Scene Generation](#scene-generation)
  - [Task Generation](#task-generation)
  - [Environment Generation](#environment-generation)
- [Policy Learning and Adaptation](#policy-learning-and-adaptation)
  - [Policy Post-Training](#policy-post-training)
  - [Test-Time Training and Adaptation](#test-time-training-and-adaptation)
- [Memory, Skill, and Program Learning](#memory-skill-and-program-learning)
  - [Experience Memory and Knowledge Consolidation](#experience-memory-and-knowledge-consolidation)
  - [Skill Acquisition and Program Learning](#skill-acquisition-and-program-learning)
- [Continual and Lifelong Robot Learning](#continual-and-lifelong-robot-learning)
  - [Continual Reinforcement Learning](#continual-reinforcement-learning)
  - [Capability Retention and Cross-Task Transfer](#capability-retention-and-cross-task-transfer)
- [Toward Recursive Self-Improvement](#toward-recursive-self-improvement)
  - [Evolution of Skills, Policies, and Harnesses](#evolution-of-skills-policies-and-harnesses)
  - [Evolution of Training Experience](#evolution-of-training-experience)
  - [Evolution of Learning Mechanisms](#evolution-of-learning-mechanisms)
- [Evaluation and Benchmarks](#evaluation-and-benchmarks)
  - [Manipulation Capabilities](#manipulation-capabilities)
  - [Generalization and Robustness](#generalization-and-robustness)
  - [Agentic Execution and Recovery](#agentic-execution-and-recovery)
  - [Continual Learning and Self-Improvement](#continual-learning-and-self-improvement)
- [Open Challenges and Future Directions](#open-challenges-and-future-directions)
  - [Open Challenges](#open-challenges)
  - [Future Directions](#future-directions)

## Survey

Survey and perspective resources grounding the discussion of recursive self-improvement. See Section 5 of the survey.

- The Last AI Built by Humans: Toward Genuine Recursive Self-Improvement [[arXiv2026]](https://arxiv.org/abs/2609.11873) <!-- survey-ref:192 -->

- Toward Recursive Self-Improvement in Physical AI [[arXiv2026]](https://arxiv.org/abs/2610.29677) <!-- survey-ref:193 -->

<p align="right">(<a href="#top">back to top</a>)</p>

## Vision-Language-Action Models

Instruction-conditioned action generation through tokenization, generative action modeling, latent actions, and intermediate reasoning. See Section 2.1 of the survey.

### Action Tokenization and Autoregressive Modeling

*Survey Section 2.1.1.*

- MolmoAct2: Action Reasoning Models for Real-World Deployment [[arXiv2026]](https://arxiv.org/abs/2605.02881) [[Code]](https://github.com/allenai/molmoact2) ![GitHub stars](https://img.shields.io/github/stars/allenai/molmoact2.svg?style=social&label=Star&maxAge=2592000) <!-- survey-ref:26 -->

- FAST: Efficient Action Tokenization for Vision-Language-Action Models [[arXiv2025]](https://arxiv.org/abs/2501.09747) <!-- survey-ref:24 -->

- Fine-Tuning Vision-Language-Action Models: Optimizing Speed and Success [[arXiv2025]](https://arxiv.org/abs/2502.19645) [[Code]](https://github.com/moojink/openvla-oft) ![GitHub stars](https://img.shields.io/github/stars/moojink/openvla-oft.svg?style=social&label=Star&maxAge=2592000) [[Project]](https://openvla-oft.github.io/) <!-- survey-ref:27 -->

- VQ-VLA: Improving Vision-Language-Action Models via Scaling Vector-Quantized Action Tokenizers [[ICCV2025]](https://arxiv.org/abs/2507.01016) [[Code]](https://github.com/xiaoxiao0406/VQ-VLA) ![GitHub stars](https://img.shields.io/github/stars/xiaoxiao0406/VQ-VLA.svg?style=social&label=Star&maxAge=2592000) <!-- survey-ref:25 -->

- OpenVLA: An Open-Source Vision-Language-Action Model [[CoRL2024]](https://arxiv.org/abs/2406.09246) [[Code]](https://github.com/openvla/openvla) ![GitHub stars](https://img.shields.io/github/stars/openvla/openvla.svg?style=social&label=Star&maxAge=2592000) <!-- survey-ref:2 -->

- RT-1: Robotics Transformer for Real-World Control at Scale [[RSS2023]](https://arxiv.org/abs/2212.06817) [[Code]](https://github.com/google-research/robotics_transformer) ![GitHub stars](https://img.shields.io/github/stars/google-research/robotics_transformer.svg?style=social&label=Star&maxAge=2592000) [[Project]](https://robotics-transformer1.github.io/) <!-- survey-ref:23 -->

- RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control [[CoRL2023]](https://arxiv.org/abs/2307.15818) [[Project]](https://robotics-transformer2.github.io/) <!-- survey-ref:1 -->

### Diffusion and Flow-Based Action Modeling

*Survey Section 2.1.2.*

- A Pragmatic VLA Foundation Model [[arXiv2026]](https://arxiv.org/abs/2601.18692) <!-- survey-ref:31 -->

- From Foundation to Application: Improving VLA Models in Practice [[arXiv2026]](https://arxiv.org/abs/2607.06403) <!-- survey-ref:36 -->

- π0.7: A Steerable Generalist Robotic Foundation Model with Emergent Capabilities [[arXiv2026]](https://arxiv.org/abs/2604.15483) <!-- survey-ref:38 -->

- DiffusionVLA: Scaling Robot Foundation Models via Unified Diffusion and Autoregression [[ICML2025]](https://arxiv.org/abs/2412.03293) [[Project]](https://diffusion-vla.github.io/) <!-- survey-ref:32 -->

- Discrete Diffusion VLA: Bringing Discrete Diffusion to Action Decoding in Vision-Language-Action Policies [[arXiv2025]](https://arxiv.org/abs/2508.20072) [[Code]](https://github.com/Liang-ZX/DiscreteDiffusionVLA) ![GitHub stars](https://img.shields.io/github/stars/Liang-ZX/DiscreteDiffusionVLA.svg?style=social&label=Star&maxAge=2592000) <!-- survey-ref:34 -->

- EfficientVLA: Training-Free Acceleration and Compression for Vision-Language-Action Models [[arXiv2025]](https://arxiv.org/abs/2506.10100) [[Code]](https://github.com/YantaiYang-05/EfficientVLA) ![GitHub stars](https://img.shields.io/github/stars/YantaiYang-05/EfficientVLA.svg?style=social&label=Star&maxAge=2592000) <!-- survey-ref:40 -->

- HybridVLA: Collaborative Diffusion and Autoregression in a Unified Vision-Language-Action Model [[arXiv2025]](https://arxiv.org/abs/2503.10631) [[Code]](https://github.com/PKU-HMI-Lab/Hybrid-VLA) ![GitHub stars](https://img.shields.io/github/stars/PKU-HMI-Lab/Hybrid-VLA.svg?style=social&label=Star&maxAge=2592000) [[Project]](https://hybrid-vla.github.io/) <!-- survey-ref:33 -->

- RDT-1B: A Diffusion Foundation Model for Bimanual Manipulation [[ICLR2025]](https://arxiv.org/abs/2410.07864) [[Code]](https://github.com/thu-ml/RoboticsDiffusionTransformer) ![GitHub stars](https://img.shields.io/github/stars/thu-ml/RoboticsDiffusionTransformer.svg?style=social&label=Star&maxAge=2592000) <!-- survey-ref:30 -->

- SmolVLA: A Vision-Language-Action Model for Affordable and Efficient Robotics [[arXiv2025]](https://arxiv.org/abs/2506.01844) [[Code]](https://github.com/huggingface/lerobot) ![GitHub stars](https://img.shields.io/github/stars/huggingface/lerobot.svg?style=social&label=Star&maxAge=2592000) <!-- survey-ref:39 -->

- X-VLA: Soft-Prompted Transformer as Scalable Cross-Embodiment Vision-Language-Action Model [[arXiv2025]](https://arxiv.org/abs/2510.10274) <!-- survey-ref:35 -->

- π0.5: a Vision-Language-Action Model with Open-World Generalization [[arXiv2025]](https://arxiv.org/abs/2504.16054) [[Code]](https://github.com/Physical-Intelligence/openpi) ![GitHub stars](https://img.shields.io/github/stars/Physical-Intelligence/openpi.svg?style=social&label=Star&maxAge=2592000) <!-- survey-ref:37 -->

- π0: A Vision-Language-Action Flow Model for General Robot Control [[RSS2025]](https://arxiv.org/abs/2410.24164) [[Code]](https://github.com/Physical-Intelligence/openpi) ![GitHub stars](https://img.shields.io/github/stars/Physical-Intelligence/openpi.svg?style=social&label=Star&maxAge=2592000) <!-- survey-ref:19 -->

- Diffusion Policy: Visuomotor Policy Learning via Action Diffusion [[RSS2023]](https://arxiv.org/abs/2303.04137) [[Code]](https://github.com/real-stanford/diffusion_policy) ![GitHub stars](https://img.shields.io/github/stars/real-stanford/diffusion_policy.svg?style=social&label=Star&maxAge=2592000) <!-- survey-ref:29 -->

- Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware [[RSS2023]](https://arxiv.org/abs/2304.13705) [[Code]](https://github.com/tonyzhaozh/act) ![GitHub stars](https://img.shields.io/github/stars/tonyzhaozh/act.svg?style=social&label=Star&maxAge=2592000) [[Project]](https://tonyzhaozh.github.io/aloha/) <!-- survey-ref:28 -->

### Latent Action Learning and Transfer

*Survey Section 2.1.3.*

- From Pixels to Tokens: A Systematic Study of Latent Action Supervision for Vision-Language-Action Models [[arXiv2026]](https://arxiv.org/abs/2605.04678) <!-- survey-ref:44 -->

- LARA: Latent Action Representation Alignment for Vision-Language-Action Models [[ICML2026]](https://arxiv.org/abs/2606.07100) [[Code]](https://github.com/lmy1001/LARA) ![GitHub stars](https://img.shields.io/github/stars/lmy1001/LARA.svg?style=social&label=Star&maxAge=2592000) [[Project]](https://lmy1001.github.io/ICML26_LARA/) <!-- survey-ref:45 -->

- Universal Actions for Enhanced Embodied Foundation Models [[CVPR2025]](https://arxiv.org/abs/2501.10105) <!-- survey-ref:43 -->

- UniVLA: Learning to Act Anywhere with Task-centric Latent Actions [[arXiv2025]](https://arxiv.org/abs/2505.06111) [[Code]](https://github.com/OpenDriveLab/UniVLA) ![GitHub stars](https://img.shields.io/github/stars/OpenDriveLab/UniVLA.svg?style=social&label=Star&maxAge=2592000) <!-- survey-ref:42 -->

- Latent Action Pretraining from Videos [[arXiv2024]](https://arxiv.org/abs/2410.11758) <!-- survey-ref:41 -->

### Reasoning-Augmented Action Modeling

*Survey Section 2.1.4.*

- Fast-ThinkAct: Efficient Vision-Language-Action Reasoning via Verbalizable Latent Planning [[arXiv2026]](https://arxiv.org/abs/2601.09708) <!-- survey-ref:51 -->

- MolmoAct2: Action Reasoning Models for Real-World Deployment [[arXiv2026]](https://arxiv.org/abs/2605.02881) [[Code]](https://github.com/allenai/molmoact2) ![GitHub stars](https://img.shields.io/github/stars/allenai/molmoact2.svg?style=social&label=Star&maxAge=2592000) <!-- survey-ref:26 -->

- CoT-VLA: Visual Chain-of-Thought Reasoning for Vision-Language-Action Models [[CVPR2025]](https://arxiv.org/abs/2503.22020) <!-- survey-ref:46 -->

- Gemini Robotics 1.5: Pushing the Frontier of Generalist Robots with Advanced Embodied Reasoning, Thinking, and Motion Transfer [[arXiv2025]](https://arxiv.org/abs/2510.03342) <!-- survey-ref:47 -->

- InternVLA-M1: A Spatially Guided Vision-Language-Action Framework for Generalist Robot Policy [[arXiv2025]](https://arxiv.org/abs/2510.13778) [[Code]](https://github.com/InternRobotics/InternVLA-M1) ![GitHub stars](https://img.shields.io/github/stars/InternRobotics/InternVLA-M1.svg?style=social&label=Star&maxAge=2592000) <!-- survey-ref:50 -->

- Magma: A Foundation Model for Multimodal AI Agents [[CVPR2025]](https://arxiv.org/abs/2502.13130) [[Code]](https://github.com/microsoft/Magma) ![GitHub stars](https://img.shields.io/github/stars/microsoft/Magma.svg?style=social&label=Star&maxAge=2592000) [[Project]](https://microsoft.github.io/Magma/) <!-- survey-ref:48 -->

- MolmoAct: Action Reasoning Models that can Reason in Space [[arXiv2025]](https://arxiv.org/abs/2508.07917) [[Code]](https://github.com/allenai/molmoact) ![GitHub stars](https://img.shields.io/github/stars/allenai/molmoact.svg?style=social&label=Star&maxAge=2592000) <!-- survey-ref:49 -->

<p align="right">(<a href="#top">back to top</a>)</p>

## World Action Models

Predictive representations, joint world-action generation, efficient inference, and the use of predicted outcomes for action selection. See Section 2.2.

### Predictive Representation Learning for Control

*Survey Section 2.2.1.*

- Video Prediction Policy 2: Predict Better, Act Better [[arXiv2026]](https://arxiv.org/abs/2610.10270) <!-- survey-ref:55 -->

- GR-2: A Generative Video-Language-Action Model with Web-Scale Knowledge for Robot Manipulation [[arXiv2024]](https://arxiv.org/abs/2410.06158) [[Project]](https://gr2-manipulation.github.io/) <!-- survey-ref:53 -->

- Video Prediction Policy: A Generalist Robot Policy with Predictive Visual Representations [[arXiv2024]](https://arxiv.org/abs/2412.14803) [[Project]](https://video-prediction-policy.github.io/) <!-- survey-ref:54 -->

- Unleashing Large-Scale Video Generative Pre-training for Visual Robot Manipulation [[arXiv2023]](https://arxiv.org/abs/2312.13139) [[Code]](https://github.com/bytedance/GR-1) ![GitHub stars](https://img.shields.io/github/stars/bytedance/GR-1.svg?style=social&label=Star&maxAge=2592000) [[Project]](https://gr1-manipulation.github.io/) <!-- survey-ref:52 -->

### Joint World-Action Modeling

*Survey Section 2.2.2.*

- Causal World Modeling for Robot Control [[arXiv2026]](https://arxiv.org/abs/2601.21998) <!-- survey-ref:60 -->

- EgoWAM: World Action Models Beyond Pixels with In-the-Wild Egocentric Human Data [[arXiv2026]](https://arxiv.org/abs/2607.08436) <!-- survey-ref:63 -->

- Native Video-Action Pretraining for Generalizable Robot Control [[arXiv2026]](https://arxiv.org/abs/2607.08639) <!-- survey-ref:61 -->

- OpenWAM: An Open, Modular Exploration Towards Systematic World-Action Model Pretraining [[arXiv2026]](https://arxiv.org/abs/2609.07398) [[Code]](https://github.com/OpenWAM/OpenWAM) ![GitHub stars](https://img.shields.io/github/stars/OpenWAM/OpenWAM.svg?style=social&label=Star&maxAge=2592000) <!-- survey-ref:58 -->

- Unified 4D World Action Modeling from Video Priors with Asynchronous Denoising [[arXiv2026]](https://arxiv.org/abs/2604.26694) <!-- survey-ref:62 -->

- WALL-WM: Carving World Action Modeling at the Event Joints [[arXiv2026]](https://arxiv.org/abs/2606.01955) [[Code]](https://github.com/X-Square-Robot/wall-wm) ![GitHub stars](https://img.shields.io/github/stars/X-Square-Robot/wall-wm.svg?style=social&label=Star&maxAge=2592000) <!-- survey-ref:64 -->

- World Action Models are Zero-shot Policies [[arXiv2026]](https://arxiv.org/abs/2602.15922) [[Code]](https://github.com/dreamzero0/dreamzero) ![GitHub stars](https://img.shields.io/github/stars/dreamzero0/dreamzero.svg?style=social&label=Star&maxAge=2592000) [[Project]](https://dreamzero0.github.io/) <!-- survey-ref:3 -->

- Motus: A Unified Latent Action World Model [[arXiv2025]](https://arxiv.org/abs/2512.13030) [[Code]](https://github.com/thu-ml/Motus) ![GitHub stars](https://img.shields.io/github/stars/thu-ml/Motus.svg?style=social&label=Star&maxAge=2592000) [[Project]](https://motus-robotics.github.io/motus) <!-- survey-ref:59 -->

- Unified World Models: Coupling Video and Action Diffusion for Pretraining on Large Robotic Datasets [[arXiv2025]](https://arxiv.org/abs/2504.02792) [[Code]](https://github.com/WEIRDLabUW/unified-world-model) ![GitHub stars](https://img.shields.io/github/stars/WEIRDLabUW/unified-world-model.svg?style=social&label=Star&maxAge=2592000) [[Project]](https://weirdlabuw.github.io/uwm/) <!-- survey-ref:57 -->

- VideoVLA: Video Generators Can Be Generalizable Robot Manipulators [[NeurIPS2025]](https://arxiv.org/abs/2512.06963) [[Code]](https://github.com/VideoVLA-Project/VideoVLA) ![GitHub stars](https://img.shields.io/github/stars/VideoVLA-Project/VideoVLA.svg?style=social&label=Star&maxAge=2592000) [[Project]](https://videovla-nips2025.github.io/) <!-- survey-ref:56 -->

### Efficient World-Action Inference

*Survey Section 2.2.3.*

- Being-H0.7: A Latent World-Action Model from Egocentric Videos [[arXiv2026]](https://arxiv.org/abs/2605.00078) <!-- survey-ref:66 -->

- Fast-WAM: Do World Action Models Need Test-time Future Imagination? [[arXiv2026]](https://arxiv.org/abs/2603.16666) [[Code]](https://github.com/yuantianyuan01/FastWAM) ![GitHub stars](https://img.shields.io/github/stars/yuantianyuan01/FastWAM.svg?style=social&label=Star&maxAge=2592000) [[Project]](https://yuantianyuan01.github.io/FastWAM/) <!-- survey-ref:20 -->

- Faster-WAM: Do World Action Models Need Deep Action Modules? [[arXiv2026]](https://arxiv.org/abs/2608.02365) <!-- survey-ref:69 -->

- Faster-WAM: Efficient Inference-Time Future Conditioning for Robust World Action Models [[arXiv2026]](https://arxiv.org/abs/2608.04404) [[Code]](https://github.com/hustvl/FasterWAM) ![GitHub stars](https://img.shields.io/github/stars/hustvl/FasterWAM.svg?style=social&label=Star&maxAge=2592000) <!-- survey-ref:70 -->

- GigaWorld-Policy-0.5: A Faster and Stronger WAM Empowered by AutoResearch [[arXiv2026]](https://arxiv.org/abs/2607.13960) [[Code]](https://github.com/open-gigaai/giga-world-policy) ![GitHub stars](https://img.shields.io/github/stars/open-gigaai/giga-world-policy.svg?style=social&label=Star&maxAge=2592000) [[Project]](https://open-gigaai.github.io/giga-world-policy/) <!-- survey-ref:68 -->

- GigaWorld-Policy: An Efficient Action-Centered World–Action Model [[arXiv2026]](https://arxiv.org/abs/2603.17240) [[Code]](https://github.com/GigaAI-research/GigaWorld-Policy) ![GitHub stars](https://img.shields.io/github/stars/GigaAI-research/GigaWorld-Policy.svg?style=social&label=Star&maxAge=2592000) [[Project]](https://gigaai-research.github.io/GigaWorld-Policy/) <!-- survey-ref:65 -->

- InternW0-∆: A World Action Model Bridging Predictive Dynamics and Actions with 20K+ Hours of Open Data [[arXiv2026]](https://arxiv.org/abs/2609.31394) <!-- survey-ref:67 -->

- Sparse-WAM: Accelerating World Action Models via Action-Guided Sparse Imagination [[arXiv2026]](https://arxiv.org/abs/2609.38984) <!-- survey-ref:71 -->

### Model-Based Planning and Action Evaluation

*Survey Section 2.2.4.*

- ABot-PhysWorld: Interactive World Foundation Model for Robotic Manipulation with Physics Alignment [[arXiv2026]](https://arxiv.org/abs/2603.23376) <!-- survey-ref:72 -->

- Cosmos Policy: Fine-Tuning Video Models for Visuomotor Control and Planning [[arXiv2026]](https://arxiv.org/abs/2601.16163) [[Code]](https://github.com/NVlabs/cosmos-policy) ![GitHub stars](https://img.shields.io/github/stars/NVlabs/cosmos-policy.svg?style=social&label=Star&maxAge=2592000) <!-- survey-ref:21 -->

- How Much Can Best-of-N Help a World Action Model? Measuring Selectable Headroom and Realizing It in Closed Loop [[arXiv2026]](https://arxiv.org/abs/2610.37196) <!-- survey-ref:73 -->

- Motus2: A Self-Evolving General World Model for Dexterous Manipulation [[arXiv2026]](https://arxiv.org/abs/2608.30237) [[Code]](https://github.com/shengshu-ai/Motus2) ![GitHub stars](https://img.shields.io/github/stars/shengshu-ai/Motus2.svg?style=social&label=Star&maxAge=2592000) [[Project]](https://motus-robotics.github.io/motus2/) <!-- survey-ref:4 -->

- When Does Test-Time Search Help World Action Models? An Empirical Audit of Candidate Selection and Simulator Integrity [[arXiv2026]](https://arxiv.org/abs/2610.41970) <!-- survey-ref:74 -->

<p align="right">(<a href="#top">back to top</a>)</p>

## Agentic Models and Architectures

Integrated reasoning-action models, control through robot interfaces, and hierarchical coordination of callable policies. See Section 2.3.

### Integrated Reasoning-Action Models

*Survey Section 2.3.1.*

- ACE-Brain-0.5: A Unified Embodied Foundational Model for Physical Agentic AI [[arXiv2026]](https://arxiv.org/abs/2607.04426) [[Code]](https://github.com/DAXIAORobotics/ACE-Brain-0.5) ![GitHub stars](https://img.shields.io/github/stars/DAXIAORobotics/ACE-Brain-0.5.svg?style=social&label=Star&maxAge=2592000) <!-- survey-ref:79 -->

- Agentic World Action Models [[arXiv2026]](https://arxiv.org/abs/2610.30136) <!-- survey-ref:78 -->

- OneTwoVLA: A Unified Vision-Language-Action Model with Adaptive Reasoning [[arXiv2026]](https://arxiv.org/abs/2505.11917) <!-- survey-ref:77 -->

- TwinBrainVLA: Unleashing the Potential of Generalist VLMs for Embodied Tasks via Asymmetric Mixture-of-Transformers [[arXiv2026]](https://arxiv.org/abs/2601.14133) <!-- survey-ref:76 -->

- Skill Transformer: A Monolithic Policy for Mobile Manipulation [[ICCV2023]](https://arxiv.org/abs/2308.09873) <!-- survey-ref:75 -->

### Agent Control via Robot Interfaces

*Survey Section 2.3.2.*

- Agent as Policy for Robotic Manipulation [[arXiv2026]](https://arxiv.org/abs/2609.12541) [[Code]](https://github.com/agent-as-policy-2026/agent-as-policy) ![GitHub stars](https://img.shields.io/github/stars/agent-as-policy-2026/agent-as-policy.svg?style=social&label=Star&maxAge=2592000) <!-- survey-ref:87 -->

- An Unexpected Robot Policy: Early Evaluations of GPT-6 Astra on RoboDojo and Beyond [[arXiv2026]](https://arxiv.org/abs/2609.24170) <!-- survey-ref:89 -->

- CaP-X: A Framework for Benchmarking and Improving Coding Agents for Robot Manipulation [[ICML2026]](https://arxiv.org/abs/2603.22435) [[Code]](https://github.com/capgym/cap-x) ![GitHub stars](https://img.shields.io/github/stars/capgym/cap-x.svg?style=social&label=Star&maxAge=2592000) <!-- survey-ref:81 -->

- CaPtain: A Pipeline for Post-Training Code-as-Policy Robot Agents [[arXiv2026]](https://arxiv.org/abs/2610.40799) <!-- survey-ref:82 -->

- ETA: A New Agentic Paradigm for Embodied Tasks [[arXiv2026]](https://arxiv.org/abs/2608.03924) <!-- survey-ref:88 -->

- OpenRUA: Robot-Use Agents Are Zero-Shot Visuomotor Policies [[arXiv2026]](https://arxiv.org/abs/2610.02459) <!-- survey-ref:83 -->

- SEAR: Self-Evolving Agentic Robotics [[arXiv2026]](https://arxiv.org/abs/2610.18792) [[Code]](https://github.com/Self-Evolving-Agentic-Robotics/SEAR) ![GitHub stars](https://img.shields.io/github/stars/Self-Evolving-Agentic-Robotics/SEAR.svg?style=social&label=Star&maxAge=2592000) <!-- survey-ref:92 -->

- Transferring the Intelligence of VLMs to Robotic Control [[arXiv2026]](https://arxiv.org/abs/2609.22966) <!-- survey-ref:90 -->

- World Action Agent: Harnessing VLMs for robot manipulation via world action rehearsal [[arXiv2026]](https://arxiv.org/abs/2609.29964) <!-- survey-ref:91 -->

- OmniManip: Towards General Robotic Manipulation via Object-Centric Interaction Primitives as Spatial Constraints [[CVPR2025]](https://arxiv.org/abs/2501.03841) [[Project]](https://omnimanip.github.io/) <!-- survey-ref:86 -->

- ReKep: Spatio-Temporal Reasoning of Relational Keypoint Constraints for Robotic Manipulation [[CoRL2024]](https://arxiv.org/abs/2409.01652) [[Code]](https://github.com/huangwl18/ReKep) ![GitHub stars](https://img.shields.io/github/stars/huangwl18/ReKep.svg?style=social&label=Star&maxAge=2592000) [[Project]](https://rekep-robot.github.io/) <!-- survey-ref:85 -->

- Code as Policies: Language Model Programs for Embodied Control [[ICRA2023]](https://arxiv.org/abs/2209.07753) [[Project]](https://code-as-policies.github.io/) <!-- survey-ref:80 -->

- VoxPoser: Composable 3D Value Maps for Robotic Manipulation with Language Models [[CoRL2023]](https://arxiv.org/abs/2307.05973) [[Code]](https://github.com/huangwl18/VoxPoser) ![GitHub stars](https://img.shields.io/github/stars/huangwl18/VoxPoser.svg?style=social&label=Star&maxAge=2592000) [[Project]](https://voxposer.github.io/) <!-- survey-ref:84 -->

### Hierarchical Agent-Policy Architectures

*Survey Section 2.3.3.*

- Addressing the Orchestration Gap in Generalist Robots via Physical Agency [[arXiv2026]](https://arxiv.org/abs/2607.21725) [[Code]](https://github.com/lianegalanti/Pigey) ![GitHub stars](https://img.shields.io/github/stars/lianegalanti/Pigey.svg?style=social&label=Star&maxAge=2592000) [[Project]](https://lianegalanti.github.io/Pigey/) <!-- survey-ref:104 -->

- AWAM-0: Agentic World Action Model for Embodied Intelligence [[arXiv2026]](https://arxiv.org/abs/2611.39553) [[Project]](https://ruiqi-song.github.io/AWAM/) <!-- survey-ref:103 -->

- Cortex: A Bidirectionally Aligned Embodied Agent Framework for Long-horizon Manipulation [[arXiv2026]](https://arxiv.org/abs/2607.05377) <!-- survey-ref:95 -->

- Dream What I Can: Sparse Visual Planning for Long-Horizon Robot Manipulation [[arXiv2026]](https://arxiv.org/abs/2610.24981) <!-- survey-ref:97 -->

- Gemini Robotics ER 2 [[TechnicalMaterial2026]](https://deepmind.google/models/gemini-robotics/embodied-reasoning/) <!-- survey-ref:94 -->

- Harness VLA: Steering Frozen VLAs into Reliable Manipulation Primitives via Memory-Guided Agents [[arXiv2026]](https://arxiv.org/abs/2607.08448) <!-- survey-ref:7 -->

- HarnessWAM: Bridging Prediction and Deliberation in World Action Models [[arXiv2026]](https://arxiv.org/abs/2608.09516) <!-- survey-ref:101 -->

- HoloAgent-0: A Unified Embodied Agent Framework with 3D Spatial Memory [[arXiv2026]](https://arxiv.org/abs/2606.23565) <!-- survey-ref:111 -->

- LAW: Unifying Language, Action, and World Modeling for Agentic Physical Intelligence [[arXiv2026]](https://arxiv.org/abs/2610.23334) <!-- survey-ref:102 -->

- RoboHarness: Memory-Driven Orchestration of Heterogeneous Robot Policies for Long-Horizon Planning [[arXiv2026]](https://arxiv.org/abs/2607.18060) <!-- survey-ref:22 -->

- What Matters in Orchestrating Robot Policies: A Systematic Study of Hierarchical VLA Agents [[arXiv2026]](https://arxiv.org/abs/2606.10267) <!-- survey-ref:99 -->

- Agentic Robot: A Brain-Inspired Framework for Vision-Language-Action Models in Embodied Agents [[arXiv2025]](https://arxiv.org/abs/2505.23450) <!-- survey-ref:100 -->

- COHERENT: Collaboration of heterogeneous multirobot system with large language models [[ICRA2025]](https://arxiv.org/abs/2409.15146) [[Code]](https://github.com/MrKeee/COHERENT) ![GitHub stars](https://img.shields.io/github/stars/MrKeee/COHERENT.svg?style=social&label=Star&maxAge=2592000) <!-- survey-ref:107 -->

- EMOS: Embodiment-aware heterogeneous multi-robot operating system with LLM agents [[ICLR2025]](https://arxiv.org/abs/2410.22662) [[Code]](https://github.com/SgtVincent/EMOS) ![GitHub stars](https://img.shields.io/github/stars/SgtVincent/EMOS.svg?style=social&label=Star&maxAge=2592000) [[Project]](https://emos-project.github.io/) <!-- survey-ref:108 -->

- Gemini Robotics 1.5: Pushing the Frontier of Generalist Robots with Advanced Embodied Reasoning, Thinking, and Motion Transfer [[arXiv2025]](https://arxiv.org/abs/2510.03342) <!-- survey-ref:47 -->

- HAMSTER: Hierarchical Action Models for Open-World Robot Manipulation [[arXiv2025]](https://arxiv.org/abs/2502.05485) [[Code]](https://github.com/liyi14/HAMSTER_beta) ![GitHub stars](https://img.shields.io/github/stars/liyi14/HAMSTER_beta.svg?style=social&label=Star&maxAge=2592000) [[Project]](https://hamster-robot.github.io/) <!-- survey-ref:96 -->

- Hi Robot: Open-Ended Instruction Following with Hierarchical Vision-Language-Action Models [[ICML2025]](https://arxiv.org/abs/2502.19417) <!-- survey-ref:93 -->

- VLA-OS: Structuring and Dissecting Planning Representations and Paradigms in Vision-Language-Action Models [[arXiv2025]](https://arxiv.org/abs/2506.17561) [[Code]](https://github.com/HeegerGao/VLA-OS) ![GitHub stars](https://img.shields.io/github/stars/HeegerGao/VLA-OS.svg?style=social&label=Star&maxAge=2592000) [[Project]](https://nus-lins-lab.github.io/vlaos/) <!-- survey-ref:98 -->

- Demonstrating OK-Robot: What Really Matters in Integrating Open-Knowledge Models for Robotics [[RSS2024]](https://www.roboticsproceedings.org/rss20/p091.html) <!-- survey-ref:109 -->

- HYPERmotion: Learning Hybrid Behavior Planning for Autonomous Loco-manipulation [[CoRL2024]](https://arxiv.org/abs/2406.14655) [[Project]](https://hy-motion.github.io/) <!-- survey-ref:110 -->

- RoCo: Dialectic multirobot collaboration with large language models [[ICRA2024]](https://arxiv.org/abs/2307.04738) [[Project]](https://project-roco.github.io/) <!-- survey-ref:106 -->

- SMART-LLM: Smart Multi-Agent Robot Task Planning Using Large Language Models [[IROS2024]](https://arxiv.org/abs/2309.10062) [[Code]](https://github.com/SMARTlab-Purdue/SMART-LLM) ![GitHub stars](https://img.shields.io/github/stars/SMARTlab-Purdue/SMART-LLM.svg?style=social&label=Star&maxAge=2592000) <!-- survey-ref:105 -->

- Do As I Can, Not As I Say: Grounding Language in Robotic Affordances [[CoRL2022]](https://arxiv.org/abs/2204.01691) <!-- survey-ref:5 -->

- Inner Monologue: Embodied Reasoning through Planning with Language Models [[arXiv2022]](https://arxiv.org/abs/2207.05608) [[Project]](https://innermonologue.github.io/) <!-- survey-ref:6 -->

### Shared Execution Mechanisms (Cross-Cutting)

*Survey Section 2.3 (closing discussion).*

Cross-cutting mechanisms shared by the three architectural patterns: task-state maintenance, information acquisition, bounded policy calls, asynchronous coordination, outcome verification, and recovery. Related works from other sections are included for navigation.

- AWAM-0: Agentic World Action Model for Embodied Intelligence [[arXiv2026]](https://arxiv.org/abs/2611.39553) [[Project]](https://ruiqi-song.github.io/AWAM/) <!-- survey-ref:103 -->

- Harness VLA: Steering Frozen VLAs into Reliable Manipulation Primitives via Memory-Guided Agents [[arXiv2026]](https://arxiv.org/abs/2607.08448) <!-- survey-ref:7 -->

- PhyAgentOS: A Self-Evolving Operating System for Embodied Agents with Decoupled Cognitive Planning and Physical Execution [[arXiv2026]](https://arxiv.org/abs/2607.16636) [[Code]](https://github.com/PhyAgentOS/PhyAgentOS-core) ![GitHub stars](https://img.shields.io/github/stars/PhyAgentOS/PhyAgentOS-core.svg?style=social&label=Star&maxAge=2592000) <!-- survey-ref:8 -->

- RoboHarness: Memory-Driven Orchestration of Heterogeneous Robot Policies for Long-Horizon Planning [[arXiv2026]](https://arxiv.org/abs/2607.18060) <!-- survey-ref:22 -->

- Towards Long-Horizon Embodied Agents with Tool-Aligned Vision-Language-Action Models [[arXiv2026]](https://arxiv.org/abs/2605.13119) <!-- survey-ref:112 -->

- Code-as-Monitor: Constraint-aware Visual Programming for Reactive and Proactive Robotic Failure Detection [[CVPR2025]](https://arxiv.org/abs/2412.04455) [[Project]](https://zhoues.github.io/Code-as-Monitor/) <!-- survey-ref:116 -->

- DoReMi: Grounding Language Model by Detecting and Recovering from Plan-Execution Misalignment [[IROS2024]](https://arxiv.org/abs/2307.00329) <!-- survey-ref:115 -->

- HiRT: Enhancing Robotic Control with Hierarchical Robot Transformers [[arXiv2024]](https://arxiv.org/abs/2410.05273) <!-- survey-ref:114 -->

- Towards Synergistic, Generalized, and Efficient Dual-System for Robotic Manipulation [[arXiv2024]](https://arxiv.org/abs/2410.08001) [[Code]](https://github.com/OpenDriveLab/RoboDual) ![GitHub stars](https://img.shields.io/github/stars/OpenDriveLab/RoboDual.svg?style=social&label=Star&maxAge=2592000) [[Project]](https://robodual.github.io/) <!-- survey-ref:113 -->

- REFLECT: Summarizing Robot Experiences for Failure Explanation and Correction [[CoRL2023]](https://arxiv.org/abs/2306.15724) [[Code]](https://github.com/real-stanford/reflect) ![GitHub stars](https://img.shields.io/github/stars/real-stanford/reflect.svg?style=social&label=Star&maxAge=2592000) [[Project]](https://robot-reflect.github.io/) <!-- survey-ref:117 -->

<p align="right">(<a href="#top">back to top</a>)</p>

## Agentic Data Engines

Agentic construction and validation of assets, scenes, tasks, and executable environments for robot learning. See Section 3.

### Asset Generation

*Survey Section 3.1.*

- Articraft: An Agentic System for Scalable Articulated 3D Asset Generation [[arXiv2026]](https://arxiv.org/abs/2605.15187) [[Code]](https://github.com/articraftresearch/Articraft) ![GitHub stars](https://img.shields.io/github/stars/articraftresearch/Articraft.svg?style=social&label=Star&maxAge=2592000) [[Project]](https://articraft3d.github.io/) <!-- survey-ref:121 -->

- Awomo-SimDataEngine: Agentic Simulation-Ready World Generation [[arXiv2026]](https://arxiv.org/abs/2610.02274) <!-- survey-ref:127 -->

- EmbodiedGen V2: An Agentic, Simulation-Ready 3D World Engine for Embodied AI [[arXiv2026]](https://arxiv.org/abs/2607.07459) [[Code]](https://github.com/HorizonRobotics/EmbodiedGen) ![GitHub stars](https://img.shields.io/github/stars/HorizonRobotics/EmbodiedGen.svg?style=social&label=Star&maxAge=2592000) [[Project]](https://horizonrobotics.github.io/EmbodiedGen/) <!-- survey-ref:126 -->

- Native and Compact Structured Latents for 3D Generation [[CVPR2026]](https://arxiv.org/abs/2512.14692) [[Code]](https://github.com/microsoft/TRELLIS.2) ![GitHub stars](https://img.shields.io/github/stars/microsoft/TRELLIS.2.svg?style=social&label=Star&maxAge=2592000) [[Project]](https://microsoft.github.io/TRELLIS.2/) <!-- survey-ref:119 -->

- RFW-A: Agentic Procedural Generation of 400K Articulated Assets over 500 Categories [[arXiv2026]](https://arxiv.org/abs/2610.40333) <!-- survey-ref:125 -->

- Towards Physically Grounded Articulated 3D Assets: A Multi-Agent Pipeline and Benchmark [[arXiv2026]](https://arxiv.org/abs/2610.13947) <!-- survey-ref:122 -->

- USDCraft: Geometrically grounded programmatic modeling of articulated 3D assets for simulation [[arXiv2026]](https://arxiv.org/abs/2610.11322) <!-- survey-ref:123 -->

- Procedural Generation of Articulated Simulation-Ready Assets [[arXiv2025]](https://arxiv.org/abs/2505.10755) <!-- survey-ref:124 -->

- SAM 3D: 3Dfy anything in images [[arXiv2025]](https://arxiv.org/abs/2511.16624) <!-- survey-ref:118 -->

- Articulate-Anything: Automatic Modeling of Articulated Objects via a Vision-Language Foundation Model [[arXiv2024]](https://arxiv.org/abs/2410.13882) [[Code]](https://github.com/vlongle/articulate-anything) ![GitHub stars](https://img.shields.io/github/stars/vlongle/articulate-anything.svg?style=social&label=Star&maxAge=2592000) [[Project]](https://articulate-anything.github.io/) <!-- survey-ref:120 -->

### Scene Generation

*Survey Section 3.2.*

- ARSTAG: An Agentic Real2Sim2Real System for Task-Specific Robot Data Generation [[arXiv2026]](https://arxiv.org/abs/2609.24563) [[Project]](https://boweili666.github.io/ARSTAG/) <!-- survey-ref:136 -->

- EmbodiedSmith: Scaling Embodied Data through Recursive Self-Improvement Flywheel in Simulation [[arXiv2026]](https://arxiv.org/abs/2610.07969) <!-- survey-ref:135 -->

- GIF: Agentic Generation of Interactive and Functional Object Compositions for Robot Learning [[arXiv2026]](https://arxiv.org/abs/2609.05927) <!-- survey-ref:133 -->

- SAGE: Scalable Agentic 3D Scene Generation for Embodied AI [[arXiv2026]](https://arxiv.org/abs/2602.10116) [[Code]](https://github.com/NVlabs/sage) ![GitHub stars](https://img.shields.io/github/stars/NVlabs/sage.svg?style=social&label=Star&maxAge=2592000) [[Project]](https://nvlabs.github.io/sage/) <!-- survey-ref:131 -->

- SceneEval: Evaluating Semantic Coherence in Text-Conditioned 3D Indoor Scene Synthesis [[WACV2026]](https://arxiv.org/abs/2503.14756) [[Code]](https://github.com/3dlg-hcvc/SceneEval) ![GitHub stars](https://img.shields.io/github/stars/3dlg-hcvc/SceneEval.svg?style=social&label=Star&maxAge=2592000) [[Project]](https://3dlg-hcvc.github.io/SceneEval/) <!-- survey-ref:132 -->

- SceneRig: An Agentic System for Simulation-Ready 3D Scene Reconstruction from Single Images [[arXiv2026]](https://arxiv.org/abs/2610.28585) <!-- survey-ref:134 -->

- SceneSmith: Agentic Generation of Simulation-Ready Indoor Scenes [[arXiv2026]](https://arxiv.org/abs/2602.09153) [[Code]](https://github.com/nepfaff/scenesmith) ![GitHub stars](https://img.shields.io/github/stars/nepfaff/scenesmith.svg?style=social&label=Star&maxAge=2592000) <!-- survey-ref:16 -->

- AgentWorld: An Interactive Simulation Platform for Scene Construction and Mobile Robotic Manipulation [[CoRL2025]](https://arxiv.org/abs/2508.07770) <!-- survey-ref:129 -->

- SceneWeaver: All-in-One 3D Scene Synthesis with an Extensible and Self-Reflective Agent [[NeurIPS2025]](https://arxiv.org/abs/2509.20414) [[Code]](https://github.com/Scene-Weaver/SceneWeaver) ![GitHub stars](https://img.shields.io/github/stars/Scene-Weaver/SceneWeaver.svg?style=social&label=Star&maxAge=2592000) [[Project]](https://scene-weaver.github.io/) <!-- survey-ref:130 -->

- Holodeck: Language Guided Generation of 3D Embodied AI Environments [[CVPR2024]](https://arxiv.org/abs/2312.09067) [[Code]](https://github.com/allenai/Holodeck) ![GitHub stars](https://img.shields.io/github/stars/allenai/Holodeck.svg?style=social&label=Star&maxAge=2592000) <!-- survey-ref:128 -->

- RoboGen: Towards Unleashing Infinite Data for Automated Robot Learning via Generative Simulation [[ICML2024]](https://arxiv.org/abs/2311.01455) [[Code]](https://github.com/Genesis-Embodied-AI/RoboGen) ![GitHub stars](https://img.shields.io/github/stars/Genesis-Embodied-AI/RoboGen.svg?style=social&label=Star&maxAge=2592000) [[Project]](https://robogen-ai.github.io/) <!-- survey-ref:12 -->

### Task Generation

*Survey Section 3.3.*

- EmbodiedSmith: Scaling Embodied Data through Recursive Self-Improvement Flywheel in Simulation [[arXiv2026]](https://arxiv.org/abs/2610.07969) <!-- survey-ref:135 -->

- RoboGene: Diversity-Driven Agentic Task Generation Framework for VLA Pre-training [[arXiv2026]](https://arxiv.org/abs/2602.16444) <!-- survey-ref:139 -->

- Scene2Demo: Self-Evolving Embodied Data Generation via Object-Action Graph [[arXiv2026]](https://arxiv.org/abs/2602.12065) [[Project]](https://scene2demo-anon.github.io/) <!-- survey-ref:17 -->

- GenSim2: Scaling Robot Data Generation with Multi-modal and Reasoning LLMs [[arXiv2024]](https://arxiv.org/abs/2410.03645) [[Code]](https://github.com/GenSim2/GenSim2) ![GitHub stars](https://img.shields.io/github/stars/GenSim2/GenSim2.svg?style=social&label=Star&maxAge=2592000) [[Project]](https://gensim2.github.io/) <!-- survey-ref:138 -->

- RoboGen: Towards Unleashing Infinite Data for Automated Robot Learning via Generative Simulation [[ICML2024]](https://arxiv.org/abs/2311.01455) [[Code]](https://github.com/Genesis-Embodied-AI/RoboGen) ![GitHub stars](https://img.shields.io/github/stars/Genesis-Embodied-AI/RoboGen.svg?style=social&label=Star&maxAge=2592000) [[Project]](https://robogen-ai.github.io/) <!-- survey-ref:12 -->

- GenSim: Generating Robotic Simulation Tasks via Large Language Models [[arXiv2023]](https://arxiv.org/abs/2310.01361) [[Code]](https://github.com/liruiw/GenSim) ![GitHub stars](https://img.shields.io/github/stars/liruiw/GenSim.svg?style=social&label=Star&maxAge=2592000) [[Project]](https://gen-sim.github.io/) <!-- survey-ref:137 -->

### Environment Generation

*Survey Section 3.4.*

- ARSTAG: An Agentic Real2Sim2Real System for Task-Specific Robot Data Generation [[arXiv2026]](https://arxiv.org/abs/2609.24563) [[Project]](https://boweili666.github.io/ARSTAG/) <!-- survey-ref:136 -->

- Awomo-SimDataEngine: Agentic Simulation-Ready World Generation [[arXiv2026]](https://arxiv.org/abs/2610.02274) <!-- survey-ref:127 -->

- SimWorld Studio: Automatic Environment Generation with Evolving Coding Agent for Embodied Agent Learning [[arXiv2026]](https://arxiv.org/abs/2605.09423) <!-- survey-ref:141 -->

- SRPlatform: An Agentic Pipeline for Natural Language-Driven Robot Simulation Environment Synthesis [[arXiv2026]](https://arxiv.org/abs/2605.14700) <!-- survey-ref:140 -->

<p align="right">(<a href="#top">back to top</a>)</p>

## Policy Learning and Adaptation

Policy refinement from collected experience and adaptation to conditions encountered during deployment. See Section 4.1.

### Policy Post-Training

*Survey Section 4.1.1.*

- Hi-WM: Human-in-the-World-Model for Scalable Robot Post-Training [[arXiv2026]](https://arxiv.org/abs/2604.21741) <!-- survey-ref:158 -->

- Large Reward Models: Generalizable Online Robot Reward Generation with Vision-Language Models [[arXiv2026]](https://arxiv.org/abs/2603.16065) <!-- survey-ref:152 -->

- RISE: Self-Improving Robot Policy with Compositional World Model [[RSS2026]](https://arxiv.org/abs/2602.11075) [[Code]](https://github.com/OpenDriveLab/RISE) ![GitHub stars](https://img.shields.io/github/stars/OpenDriveLab/RISE.svg?style=social&label=Star&maxAge=2592000) <!-- survey-ref:155 -->

- RL-100: Performant Robotic Manipulation with Real-World Reinforcement Learning [[ScienceRobotics2026]](https://arxiv.org/abs/2510.14830) [[Code]](https://github.com/Lei-Kun/RL-100) ![GitHub stars](https://img.shields.io/github/stars/Lei-Kun/RL-100.svg?style=social&label=Star&maxAge=2592000) <!-- survey-ref:145 -->

- RoboReward: General-Purpose Vision-Language Reward Models for Robotics [[arXiv2026]](https://arxiv.org/abs/2601.00675) <!-- survey-ref:151 -->

- Robot Self-Improvement via Human-Video Dynamics Models [[arXiv2026]](https://arxiv.org/abs/2606.21406) <!-- survey-ref:157 -->

- SARM2: Multi-Task Stage Aware Reward Modeling for Self Improving Robotic Manipulation [[arXiv2026]](https://arxiv.org/abs/2606.10305) <!-- survey-ref:153 -->

- Self-Improving Vision-Language-Action Models with Data Generation via Residual RL [[ICLR2026]](https://arxiv.org/abs/2511.00091) <!-- survey-ref:147 -->

- SimpleVLA-RL: Scaling VLA Training via Reinforcement Learning [[ICLR2026]](https://arxiv.org/abs/2509.09674) [[Code]](https://github.com/PRIME-RL/SimpleVLA-RL) ![GitHub stars](https://img.shields.io/github/stars/PRIME-RL/SimpleVLA-RL.svg?style=social&label=Star&maxAge=2592000) <!-- survey-ref:144 -->

- SmoothRL: Online Reinforcement Learning During Asynchronous Execution [[arXiv2026]](https://arxiv.org/abs/2608.29768) <!-- survey-ref:149 -->

- What Matters for Batch Online Reinforcement Learning in Robotics? [[ICLR2026]](https://arxiv.org/abs/2505.08078) [[Project]](https://pd-perry.github.io/batch-online-rl/) <!-- survey-ref:148 -->

- WoVR: World Models as Reliable Simulators for Post-Training VLA Policies with RL [[arXiv2026]](https://arxiv.org/abs/2602.13977) <!-- survey-ref:156 -->

- EvoVLA: Self-Evolving Vision-Language-Action Model [[arXiv2025]](https://arxiv.org/abs/2511.16166) <!-- survey-ref:154 -->

- LACY: A Vision-Language Model-based Language-Action Cycle for Self-Improving Robotic Manipulation [[arXiv2025]](https://arxiv.org/abs/2511.02239) <!-- survey-ref:143 -->

- Self-Improving Embodied Foundation Models [[NeurIPS2025]](https://arxiv.org/abs/2509.15155) [[Project]](https://self-improving-efms.github.io/) <!-- survey-ref:146 -->

- π∗0.6: a VLA That Learns From Experience [[arXiv2025]](https://arxiv.org/abs/2511.14759) <!-- survey-ref:13 -->

- Autonomous Improvement of Instruction Following Skills via Foundation Models [[CoRL2024]](https://arxiv.org/abs/2407.20635) [[Project]](https://soar-autonomous-improvement.github.io/) <!-- survey-ref:142 -->

- AutoRT: Embodied Foundation Models for Large Scale Orchestration of Robotic Agents [[arXiv2024]](https://arxiv.org/abs/2401.12963) <!-- survey-ref:252 -->

- Eureka: Human-Level Reward Design via Coding Large Language Models [[ICLR2024]](https://arxiv.org/abs/2310.12931) [[Code]](https://github.com/eureka-research/Eureka) ![GitHub stars](https://img.shields.io/github/stars/eureka-research/Eureka.svg?style=social&label=Star&maxAge=2592000) [[Project]](https://eureka-research.github.io/) <!-- survey-ref:150 -->

- RoboCat: A Self-Improving Generalist Agent for Robotic Manipulation [[arXiv2023]](https://arxiv.org/abs/2306.11706) <!-- survey-ref:9 -->

### Test-Time Training and Adaptation

*Survey Section 4.1.2.*

- Agentic-VLA: Efficient Online Adaptation for Vision-Language-Action Models [[arXiv2026]](https://arxiv.org/abs/2605.22896) <!-- survey-ref:160 -->

- RoboTTT: Context Scaling for Robot Policies [[arXiv2026]](https://arxiv.org/abs/2607.15275) [[Project]](https://research.nvidia.com/labs/gear/robottt/) <!-- survey-ref:164 -->

- Test-Time Training for Visual Foresight Vision-Language-Action Models [[arXiv2026]](https://arxiv.org/abs/2605.08215) [[Code]](https://github.com/sangwu99/T3VF) ![GitHub stars](https://img.shields.io/github/stars/sangwu99/T3VF.svg?style=social&label=Star&maxAge=2592000) <!-- survey-ref:162 -->

- VANE: Reliable Test-Time Training for Vision-Language-Action Models via Future Visual Representation Prediction [[arXiv2026]](https://arxiv.org/abs/2608.09448) [[Code]](https://github.com/MindVLA-Team/VANE) ![GitHub stars](https://img.shields.io/github/stars/MindVLA-Team/VANE.svg?style=social&label=Star&maxAge=2592000) [[Project]](https://mindvla-team.github.io/VANE/) <!-- survey-ref:163 -->

- EVOLVE-VLA: Test-Time Training from Environment Feedback for Vision-Language-Action Models [[arXiv2025]](https://arxiv.org/abs/2512.14666) <!-- survey-ref:159 -->

- Reflection-Based Task Adaptation for Self-Improving VLA [[arXiv2025]](https://arxiv.org/abs/2510.12710) <!-- survey-ref:161 -->

<p align="right">(<a href="#top">back to top</a>)</p>

## Memory, Skill, and Program Learning

Acquiring, refining, retaining, and reusing experience through memory, callable skills, and executable programs. See Section 4.2.

### Experience Memory and Knowledge Consolidation

*Survey Section 4.2.1.*

- ABot-AgentOS: A General Robotic Agent OS with Lifelong Multi-modal Memory [[arXiv2026]](https://arxiv.org/abs/2607.10350) <!-- survey-ref:168 -->

- Evolvable Embodied Agent for Robotic Manipulation via Long Short-Term Reflection and Optimization [[arXiv2026]](https://arxiv.org/abs/2604.13533) <!-- survey-ref:166 -->

- PhyAgentOS: A Self-Evolving Operating System for Embodied Agents with Decoupled Cognitive Planning and Physical Execution [[arXiv2026]](https://arxiv.org/abs/2607.16636) [[Code]](https://github.com/PhyAgentOS/PhyAgentOS-core) ![GitHub stars](https://img.shields.io/github/stars/PhyAgentOS/PhyAgentOS-core.svg?style=social&label=Star&maxAge=2592000) <!-- survey-ref:8 -->

- PhysMem: Scaling Test-Time Memory for Embodied Physical Reasoning [[arXiv2026]](https://arxiv.org/abs/2602.20323) <!-- survey-ref:167 -->

- RoboMemory: A Brain-inspired Multimemory Agentic Framework for Interactive Environmental Learning in Physical Embodied Systems [[arXiv2025]](https://arxiv.org/abs/2508.01415) <!-- survey-ref:165 -->

### Skill Acquisition and Program Learning

*Survey Section 4.2.2.*

- Beyond More Tasks: Axis Is Building a Composable Library of Robotic Capabilities [[IndustryReport2026]](https://axisrobotics.ai/blogs/blog/beyond-more-tasks-axis-is-building-a-composable-library-of-robotic-capabilities) <!-- survey-ref:171 -->

- CaP-X: A Framework for Benchmarking and Improving Coding Agents for Robot Manipulation [[ICML2026]](https://arxiv.org/abs/2603.22435) [[Code]](https://github.com/capgym/cap-x) ![GitHub stars](https://img.shields.io/github/stars/capgym/cap-x.svg?style=social&label=Star&maxAge=2592000) <!-- survey-ref:81 -->

- Explore, Execute, Evolve: A Skill Acquisition and Reuse Loop for Embodied Agents [[arXiv2026]](https://arxiv.org/abs/2609.37810) <!-- survey-ref:175 -->

- GaP: A Graph-as-Policy Multi-Agent Self-Learning Harness For Variational Automation Tasks [[arXiv2026]](https://arxiv.org/abs/2607.05369) <!-- survey-ref:176 -->

- HarnessPAI: An Evolving Harness for Physical AI [[arXiv2026]](https://arxiv.org/abs/2609.29166) [[Code]](https://github.com/Darwin-Agent/HarnessPAI) ![GitHub stars](https://img.shields.io/github/stars/Darwin-Agent/HarnessPAI.svg?style=social&label=Star&maxAge=2592000) [[Project]](https://darwin-agent.github.io/HarnessPAI/) <!-- survey-ref:177 -->

- Playful Agentic Robot Learning [[arXiv2026]](https://arxiv.org/abs/2606.19419) [[Code]](https://github.com/Playful-RATs/rats) ![GitHub stars](https://img.shields.io/github/stars/Playful-RATs/rats.svg?style=social&label=Star&maxAge=2592000) [[Project]](https://playful-rats.github.io/) <!-- survey-ref:173 -->

- Practice Makes Policies: Bootstrapping and Consolidating Robotic Capabilities from Zero Human Demonstrations [[arXiv2026]](https://arxiv.org/abs/2607.26809) <!-- survey-ref:169 -->

- RACaP: Agentic Reasoning, Acting, and Coding as Policies for Evolvable Robot Learning [[arXiv2026]](https://arxiv.org/abs/2609.29394) [[Code]](https://github.com/Robo-Harness/racap) ![GitHub stars](https://img.shields.io/github/stars/Robo-Harness/racap.svg?style=social&label=Star&maxAge=2592000) <!-- survey-ref:178 -->

- Teach and Grow: An Agent-Centered Architecture for General Robot Learning [[arXiv2026]](https://arxiv.org/abs/2608.17209) [[Code]](https://github.com/IRMVLab/TGL) ![GitHub stars](https://img.shields.io/github/stars/IRMVLab/TGL.svg?style=social&label=Star&maxAge=2592000) <!-- survey-ref:172 -->

- Uni-Skill: Building Self-Evolving Skill Repository for Generalizable Robotic Manipulation [[arXiv2026]](https://arxiv.org/abs/2603.02623) <!-- survey-ref:174 -->

- Zero2Skill: Bootstrapping Robot Skills through Autonomous Data Collection, Training, and Deployment [[arXiv2026]](https://arxiv.org/abs/2607.14047) <!-- survey-ref:170 -->

- Code as Policies: Language Model Programs for Embodied Control [[ICRA2023]](https://arxiv.org/abs/2209.07753) [[Project]](https://code-as-policies.github.io/) <!-- survey-ref:80 -->

<p align="right">(<a href="#top">back to top</a>)</p>

## Continual and Lifelong Robot Learning

Learning new behaviors while evaluating retention and transfer across tasks and robot embodiments. See Section 4.3.

### Continual Reinforcement Learning

*Survey Section 4.3.1.*

- CRL-VLA: Continual Vision-Language-Action Learning [[arXiv2026]](https://arxiv.org/abs/2602.03445) <!-- survey-ref:10 -->

- Towards Long-Lived Robots: Continual Learning VLA Models via Reinforcement Fine-Tuning [[arXiv2026]](https://arxiv.org/abs/2602.10503) [[Project]](https://yuan-liu-lifelong-rft.github.io/) <!-- survey-ref:180 -->

- Continuously Improving Mobile Manipulation with Autonomous Real-World RL [[CoRL2024]](https://arxiv.org/abs/2409.20568) [[Project]](https://continual-mobile-manip.github.io/) <!-- survey-ref:179 -->

### Capability Retention and Cross-Task Transfer

*Survey Section 4.3.2.*

- Can Vision-Language-Action Models Learn from Real-World Data Continually without Forgetting? [[arXiv2026]](https://arxiv.org/abs/2605.26820) <!-- survey-ref:182 -->

- CLARE: Continual Learning for Vision-Language-Action Models via Autonomous Adapter Routing and Expansion [[arXiv2026]](https://arxiv.org/abs/2601.09512) [[Code]](https://github.com/learnsyslab/clare) ![GitHub stars](https://img.shields.io/github/stars/learnsyslab/clare.svg?style=social&label=Star&maxAge=2592000) [[Project]](https://tum-lsy.github.io/clare/) <!-- survey-ref:188 -->

- Learning While Deploying: Fleet-Scale Reinforcement Learning for Generalist Robot Policies [[arXiv2026]](https://arxiv.org/abs/2605.00416) <!-- survey-ref:18 -->

- PHASER: Phase-Aware and Semantic Experience Replay for Vision-Language-Action Models [[arXiv2026]](https://arxiv.org/abs/2606.03598) <!-- survey-ref:183 -->

- Pretrained Vision-Language-Action Models are Surprisingly Resistant to Forgetting in Continual Learning [[arXiv2026]](https://arxiv.org/abs/2603.03818) [[Project]](https://ut-austin-rpl.github.io/continual-vla/) <!-- survey-ref:181 -->

- RECALL: Recovery Experience Collection for Active Lifelong Learning in Vision-Language-Action Models [[arXiv2026]](https://arxiv.org/abs/2606.23617) <!-- survey-ref:184 -->

- Towards Human-like Physical Intelligence: Lifelong Vision-Language-Action Learning for Robotic Manipulation [[arXiv2026]](https://arxiv.org/abs/2607.14852) <!-- survey-ref:11 -->

- Continual Reinforcement Learning by Planning with Online World Models [[arXiv2025]](https://arxiv.org/abs/2507.09177) <!-- survey-ref:190 -->

- Continually Evolving Skill Knowledge in Vision Language Action Model [[arXiv2025]](https://arxiv.org/abs/2511.18085) [[Project]](https://stellarvla.github.io/) <!-- survey-ref:187 -->

- Dynamic Mixture of Progressive Parameter-Efficient Expert Library for Lifelong Robot Learning [[arXiv2025]](https://arxiv.org/abs/2506.05985) [[Code]](https://github.com/HarryLui98/DMPEL) ![GitHub stars](https://img.shields.io/github/stars/HarryLui98/DMPEL.svg?style=social&label=Star&maxAge=2592000) <!-- survey-ref:186 -->

- Preserving and Combining Knowledge in Robotic Lifelong Reinforcement Learning [[NatureMachineIntelligence2025]](https://www.nature.com/articles/s42256-025-00983-2) [[Code]](https://github.com/Ghiara/LEGION) ![GitHub stars](https://img.shields.io/github/stars/Ghiara/LEGION.svg?style=social&label=Star&maxAge=2592000) [[Project]](https://ghiara.github.io/LEGION/) <!-- survey-ref:189 -->

- T2S: Tokenized Skill Scaling for Lifelong Imitation Learning [[arXiv2025]](https://arxiv.org/abs/2508.01167) <!-- survey-ref:185 -->

- Multi-Task Interactive Robot Fleet Learning with Visual World Models [[CoRL2024]](https://arxiv.org/abs/2410.22689) [[Code]](https://github.com/UT-Austin-RPL/sirius-fleet) ![GitHub stars](https://img.shields.io/github/stars/UT-Austin-RPL/sirius-fleet.svg?style=social&label=Star&maxAge=2592000) [[Project]](https://ut-austin-rpl.github.io/sirius-fleet/) <!-- survey-ref:191 -->

<p align="right">(<a href="#top">back to top</a>)</p>

## Toward Recursive Self-Improvement

We distinguish persistent capability updates, changes to training experience, and revisions to learning mechanisms. Evidence for RSI concerns whether retained mechanism revisions improve subsequent learning under matched budgets. See Section 5.

### Evolution of Skills, Policies, and Harnesses

*Survey Section 5.1.*

- AdaRSI: On-Demand Recursive Self-Improvement for Embodied Agents [[arXiv2026]](https://arxiv.org/abs/2610.20474) <!-- survey-ref:215 -->

- ASPIRE: Agentic /Skills Discovery for Robotics [[arXiv2026]](https://arxiv.org/abs/2607.00272) <!-- survey-ref:194 -->

- Co-Evolving Robot Orchestrators and Policies through Deployment [[arXiv2026]](https://arxiv.org/abs/2610.09228) <!-- survey-ref:214 -->

- EmbodiSkill: Skill-Aware Reflection for Self-Evolving Embodied Agents [[arXiv2026]](https://arxiv.org/abs/2605.10332) <!-- survey-ref:196 -->

- ESI: An Embodied Self-Improvement Flywheel for LLMVLA Agents [[arXiv2026]](https://arxiv.org/abs/2611.18176) <!-- survey-ref:200 -->

- GigaEvo-Robotics: From Failed Rollouts to Reusable Skills for Long-Horizon Tasks in Simulation and on Real Robots [[arXiv2026]](https://arxiv.org/abs/2612.02290) <!-- survey-ref:199 -->

- Learning to Compose: Recursive Self-Improvement of Shared Executable Stacks for Zero-Shot Long-Horizon Robot Manipulation [[arXiv2026]](https://arxiv.org/abs/2610.24464) <!-- survey-ref:198 -->

- Physical RSI 1.0: Recursive Self-Harness for Scaling Embodied Skills [[ProjectRelease2026]](https://github.com/PhysicalRSI/PhysicalRSI) ![GitHub stars](https://img.shields.io/github/stars/PhysicalRSI/PhysicalRSI.svg?style=social&label=Star&maxAge=2592000) <!-- survey-ref:212 -->

- Reconstruct, Practice, Go Real: Guided Self-Improvement for Embodied Agents [[arXiv2026]](https://arxiv.org/abs/2610.02204) [[Project]](https://rpg-robot.github.io/) <!-- survey-ref:195 -->

- ReSkill: Selective Self-Improvement for Robot Manipulation [[arXiv2026]](https://arxiv.org/abs/2611.10510) <!-- survey-ref:197 -->

- RHO: Your Coding Agent is Secretly a Roboticist [[arXiv2026]](https://arxiv.org/abs/2606.16458) [[Project]](https://rho-robotics.github.io/) <!-- survey-ref:210 -->

- RoboEvo2: Recursive Robot Self-Improvement via Harness-Policy Co-Evolution [[arXiv2026]](https://arxiv.org/abs/2611.34675) <!-- survey-ref:201 -->

- RoboRSI: Stable, efficient, and reusable robot self-evolution in complex real-world environments [[arXiv2026]](https://arxiv.org/abs/2610.12424) [[Code]](https://github.com/OpenSenseNova/SenseNova-RoboRSI) ![GitHub stars](https://img.shields.io/github/stars/OpenSenseNova/SenseNova-RoboRSI.svg?style=social&label=Star&maxAge=2592000) <!-- survey-ref:14 -->

- TinyAstral: Transferring Self-Evolving Harnesses to Tiny Generalist Manipulation Agents [[arXiv2026]](https://arxiv.org/abs/2610.41216) <!-- survey-ref:213 -->

- Zetta ζ: An Efficient Closed-Loop Embodied Harness for Self-Evolving Physical Intelligence [[arXiv2026]](https://arxiv.org/abs/2608.16590) [[Code]](https://github.com/air-embodied-brain/Zetta-Embodiment) ![GitHub stars](https://img.shields.io/github/stars/air-embodied-brain/Zetta-Embodiment.svg?style=social&label=Star&maxAge=2592000) [[Project]](https://air-embodied-brain.github.io/zetta/) <!-- survey-ref:211 -->

### Evolution of Training Experience

*Survey Section 5.2.*

- Agentic-Teacher: An Agentic Data Engine for Failure-Driven VLA Post-Training [[arXiv2026]](https://arxiv.org/abs/2611.17394) <!-- survey-ref:204 -->

- Agentic-VLA: Efficient Online Adaptation for Vision-Language-Action Models [[arXiv2026]](https://arxiv.org/abs/2605.22896) <!-- survey-ref:160 -->

- Beyond More Tasks: Axis Is Building a Composable Library of Robotic Capabilities [[IndustryReport2026]](https://axisrobotics.ai/blogs/blog/beyond-more-tasks-axis-is-building-a-composable-library-of-robotic-capabilities) <!-- survey-ref:171 -->

- EmbodiRSI: Recursive Self-Improvement for Data-Efficient Robot Adaptation [[arXiv2026]](https://arxiv.org/abs/2609.38905) <!-- survey-ref:202 -->

- LoopEngine: Recursive Self-Improvement of Generalist Robot Policies from Deployment Rollouts [[arXiv2026]](https://arxiv.org/abs/2612.06147) <!-- survey-ref:224 -->

- LoopWAM: Closed-Loop Generalist Policy Improvement from Deployment Rollouts [[arXiv2026]](https://arxiv.org/abs/2610.18873) <!-- survey-ref:205 -->

- Motus2: A Self-Evolving General World Model for Dexterous Manipulation [[arXiv2026]](https://arxiv.org/abs/2608.30237) [[Code]](https://github.com/shengshu-ai/Motus2) ![GitHub stars](https://img.shields.io/github/stars/shengshu-ai/Motus2.svg?style=social&label=Star&maxAge=2592000) [[Project]](https://motus-robotics.github.io/motus2/) <!-- survey-ref:4 -->

- Real2Worlds2Real: Scaling Self-Improving Agentic Real2Sim2Real for Robot Manipulation [[arXiv2026]](https://arxiv.org/abs/2611.31098) <!-- survey-ref:219 -->

- RESET: One Demonstration, One Verified World, Self-Improved Skills Across Embodiments [[arXiv2026]](https://arxiv.org/abs/2611.31894) <!-- survey-ref:218 -->

- RoboACE: Adversarial Co-Evolution for Robot Self-Improvement [[arXiv2026]](https://arxiv.org/abs/2611.13034) <!-- survey-ref:203 -->

- RoboClaw: An Agentic Framework for Scalable Long-Horizon Robotic Tasks [[arXiv2026]](https://arxiv.org/abs/2603.11558) <!-- survey-ref:221 -->

- RoboEvolve: Co-Evolving Planner-Simulator for Robotic Manipulation with Limited Data [[arXiv2026]](https://arxiv.org/abs/2605.13775) <!-- survey-ref:217 -->

- SEES: A Self-Evolving Embodied System via Failure-Guided VLA Policy Adaptation [[arXiv2026]](https://arxiv.org/abs/2609.32698) <!-- survey-ref:220 -->

- SimWorld Studio: Automatic Environment Generation with Evolving Coding Agent for Embodied Agent Learning [[arXiv2026]](https://arxiv.org/abs/2605.09423) <!-- survey-ref:141 -->

- VLAW: Iterative Co-Improvement of Vision-Language-Action Policy and World Model [[arXiv2026]](https://arxiv.org/abs/2602.12063) <!-- survey-ref:222 -->

- WorldVLA-Loop: Closed-Loop Learning of Video World Model and VLA Policy [[arXiv2026]](https://arxiv.org/abs/2602.06508) <!-- survey-ref:223 -->

- Reflection-Based Task Adaptation for Self-Improving VLA [[arXiv2025]](https://arxiv.org/abs/2510.12710) <!-- survey-ref:161 -->

- EnvGen: Generating and Adapting Environments via LLMs for Training Embodied Agents [[arXiv2024]](https://arxiv.org/abs/2403.12014) <!-- survey-ref:216 -->

### Evolution of Learning Mechanisms

*Survey Section 5.3.*

- A Controlled Study of Models, Skills, Feedback, and Curriculum in Agentic Robotics [[arXiv2026]](https://arxiv.org/abs/2611.09030) <!-- survey-ref:227 -->

- Compile Once, Run Cheap: Frozen, Portable Skills for Embodied Agents, and What Recursive Self-Improvement Adds [[arXiv2026]](https://arxiv.org/abs/2610.25114) <!-- survey-ref:230 -->

- EmbodiedRSI: Active Continual Robot Learning Through Hypothesis-Guided Co-Evolution [[arXiv2026]](https://arxiv.org/abs/2610.10498) <!-- survey-ref:208 -->

- ENPIRE: Agentic Robot Policy Self-Improvement in the Real World [[arXiv2026]](https://arxiv.org/abs/2606.19980) <!-- survey-ref:15 -->

- Flex-RSI: Benchmarking Recursive Self-Improvement of Frontier Agents [[arXiv2026]](https://arxiv.org/abs/2611.08946) <!-- survey-ref:228 -->

- GenRobot Helps Simate Top the RoboDojo Embodied Intelligence Benchmark [[MediaReport2026]](https://auto.gasgoo.com/news/202609/28I70473383C601.shtml) <!-- survey-ref:226 -->

- GigaWorld-Policy-0.5: A Faster and Stronger WAM Empowered by AutoResearch [[arXiv2026]](https://arxiv.org/abs/2607.13960) [[Code]](https://github.com/open-gigaai/giga-world-policy) ![GitHub stars](https://img.shields.io/github/stars/open-gigaai/giga-world-policy.svg?style=social&label=Star&maxAge=2592000) [[Project]](https://open-gigaai.github.io/giga-world-policy/) <!-- survey-ref:68 -->

- Grounded Recursive Self-Improvement of Robot Agents [[arXiv2026]](https://arxiv.org/abs/2611.39595) <!-- survey-ref:209 -->

- HARBOR: A Harness Framework for Agentic Robot Reinforcement Learning [[arXiv2026]](https://arxiv.org/abs/2606.08610) [[Code]](https://github.com/supersglzc/harbor-rl) ![GitHub stars](https://img.shields.io/github/stars/supersglzc/harbor-rl.svg?style=social&label=Star&maxAge=2592000) [[Project]](https://supersglzc.github.io/harbor-rl/guide/) <!-- survey-ref:225 -->

- LabApprentice: Towards Harness-Level Recursive Self-Improvement for Wetlab Robotics [[arXiv2026]](https://arxiv.org/abs/2611.40568) <!-- survey-ref:234 -->

- Learning the Task or Learning the Verifier? Rethinking Criteria Exposure in Embodied Self-Improvement [[arXiv2026]](https://arxiv.org/abs/2611.08318) <!-- survey-ref:232 -->

- PhyAgentOS: A Self-Evolving Operating System for Embodied Agents with Decoupled Cognitive Planning and Physical Execution [[arXiv2026]](https://arxiv.org/abs/2607.16636) [[Code]](https://github.com/PhyAgentOS/PhyAgentOS-core) ![GitHub stars](https://img.shields.io/github/stars/PhyAgentOS/PhyAgentOS-core.svg?style=social&label=Star&maxAge=2592000) <!-- survey-ref:8 -->

- PhysEvo: Astra Can Act, Let It [[arXiv2026]](https://arxiv.org/abs/2610.08995) <!-- survey-ref:207 -->

- PRACTICE: From Experience to Expertise in Self-Evolving Embodied Agents [[arXiv2026]](https://arxiv.org/abs/2608.30760) <!-- survey-ref:206 -->

- SEAR: Self-Evolving Agentic Robotics [[arXiv2026]](https://arxiv.org/abs/2610.18792) [[Code]](https://github.com/Self-Evolving-Agentic-Robotics/SEAR) ![GitHub stars](https://img.shields.io/github/stars/Self-Evolving-Agentic-Robotics/SEAR.svg?style=social&label=Star&maxAge=2592000) <!-- survey-ref:92 -->

- Visual Verification Enables Inference-time Steering and Autonomous Policy Improvement [[RSS2026]](https://arxiv.org/abs/2606.18247) [[Code]](https://github.com/princeton-prism/veritas) ![GitHub stars](https://img.shields.io/github/stars/princeton-prism/veritas.svg?style=social&label=Star&maxAge=2592000) [[Project]](https://veritas-improvement.github.io/) <!-- survey-ref:233 -->

- Waiting for Gödel: Do Self-Improving Agents Improve at Improving? [[arXiv2026]](https://arxiv.org/abs/2612.06167) <!-- survey-ref:231 -->

- What Stops Recursive Self-Improvement in Robotics? Lessons from 123 Rounds of Agentic Skill Discovery [[arXiv2026]](https://arxiv.org/abs/2609.31760) <!-- survey-ref:235 -->

- Where Is Physical RSI Capability From? An Observational Scaling Law of LLM-as-Policy [[arXiv2026]](https://arxiv.org/abs/2610.26848) <!-- survey-ref:229 -->

<p align="right">(<a href="#top">back to top</a>)</p>

## Evaluation and Benchmarks

Benchmarks for manipulation, distribution shifts, agentic execution, recovery, continual learning, and the evaluation of improvement mechanisms. See Section 6.1.

### Manipulation Capabilities

*Survey Section 6.1.1.*

- RoboTwin 2.0: A Scalable Data Generator and Benchmark with Strong Domain Randomization for Robust Bimanual Robotic Manipulation [[ICML2026]](https://arxiv.org/abs/2506.18088) [[Code]](https://github.com/RoboTwin-Platform/RoboTwin) ![GitHub stars](https://img.shields.io/github/stars/RoboTwin-Platform/RoboTwin.svg?style=social&label=Star&maxAge=2592000) [[Project]](https://robotwin-platform.github.io/) <!-- survey-ref:240 -->

- Demonstrating GPU Parallelized Robot Simulation and Rendering for Generalizable Embodied AI with ManiSkill3 [[RSS2025]](https://www.roboticsproceedings.org/rss21/p021.html) [[Code]](https://github.com/mani-skill/ManiSkill) ![GitHub stars](https://img.shields.io/github/stars/mani-skill/ManiSkill.svg?style=social&label=Star&maxAge=2592000) <!-- survey-ref:237 -->

- LIBERO: Benchmarking Knowledge Transfer for Lifelong Robot Learning [[NeurIPS2023]](https://arxiv.org/abs/2306.03310) [[Code]](https://github.com/Lifelong-Robot-Learning/LIBERO) ![GitHub stars](https://img.shields.io/github/stars/Lifelong-Robot-Learning/LIBERO.svg?style=social&label=Star&maxAge=2592000) <!-- survey-ref:239 -->

- CALVIN: A Benchmark for Language-Conditioned Policy Learning for Long-Horizon Robot Manipulation Tasks [[RA-L2022]](https://arxiv.org/abs/2112.03227) [[Code]](https://github.com/mees/calvin) ![GitHub stars](https://img.shields.io/github/stars/mees/calvin.svg?style=social&label=Star&maxAge=2592000) <!-- survey-ref:238 -->

- RLBench: The Robot Learning Benchmark &amp; Learning Environment [[RA-L2020]](https://arxiv.org/abs/1909.12271) [[Code]](https://github.com/stepjam/RLBench) ![GitHub stars](https://img.shields.io/github/stars/stepjam/RLBench.svg?style=social&label=Star&maxAge=2592000) <!-- survey-ref:236 -->

### Generalization and Robustness

*Survey Section 6.1.2.*

- Colosseum V2: Benchmarking Generalization for Vision-Language-Action Models [[RA-L2026]](https://arxiv.org/abs/2605.27759) [[Project]](https://colosseum-v2.github.io/) <!-- survey-ref:244 -->

- RoboCasa365: A Large-Scale Simulation Framework for Training and Benchmarking Generalist Robots [[ICLR2026]](https://arxiv.org/abs/2603.04356) [[Code]](https://github.com/robocasa/robocasa) ![GitHub stars](https://img.shields.io/github/stars/robocasa/robocasa.svg?style=social&label=Star&maxAge=2592000) <!-- survey-ref:241 -->

- RoboDojo: A Unified Sim-and-Real Benchmark for Comprehensive Evaluation of Generalist Robot Manipulation Policies [[arXiv2026]](https://arxiv.org/abs/2607.04434) [[Code]](https://github.com/RoboDojo-Benchmark/RoboDojo) ![GitHub stars](https://img.shields.io/github/stars/RoboDojo-Benchmark/RoboDojo.svg?style=social&label=Star&maxAge=2592000) [[Project]](https://robodojo-benchmark.com/) <!-- survey-ref:246 -->

- RobotWorld: Benchmarking Multimodal Agents for Robot Use Across Diverse Tasks and Embodiments [[arXiv2026]](https://arxiv.org/abs/2610.10409) <!-- survey-ref:243 -->

- Evaluating Real-World Robot Manipulation Policies in Simulation [[CoRL2024]](https://arxiv.org/abs/2405.05941) [[Code]](https://github.com/simpler-env/SimplerEnv) ![GitHub stars](https://img.shields.io/github/stars/simpler-env/SimplerEnv.svg?style=social&label=Star&maxAge=2592000) <!-- survey-ref:245 -->

- BEHAVIOR-1K: A Benchmark for Embodied AI with 1,000 Everyday Activities and Realistic Simulation [[CoRL2022]](https://proceedings.mlr.press/v205/li23a.html) [[Code]](https://github.com/StanfordVL/BEHAVIOR-1K) ![GitHub stars](https://img.shields.io/github/stars/StanfordVL/BEHAVIOR-1K.svg?style=social&label=Star&maxAge=2592000) <!-- survey-ref:242 -->

### Agentic Execution and Recovery

*Survey Section 6.1.3.*

- CaP-X: A Framework for Benchmarking and Improving Coding Agents for Robot Manipulation [[ICML2026]](https://arxiv.org/abs/2603.22435) [[Code]](https://github.com/capgym/cap-x) ![GitHub stars](https://img.shields.io/github/stars/capgym/cap-x.svg?style=social&label=Star&maxAge=2592000) <!-- survey-ref:81 -->

- LIBERO-RECOVER: Beyond Task Success Towards Failure Recovery in Robotic Manipulation Models [[arXiv2026]](https://arxiv.org/abs/2609.05178) [[Project]](https://liulin815.github.io/LIBERO-Recovery/) <!-- survey-ref:250 -->

- RMBench: Memory-Dependent Robotic Manipulation Benchmark with Insights into Policy Design [[arXiv2026]](https://arxiv.org/abs/2603.01229) [[Code]](https://github.com/RoboTwin-Platform/RMBench) ![GitHub stars](https://img.shields.io/github/stars/RoboTwin-Platform/RMBench.svg?style=social&label=Star&maxAge=2592000) [[Project]](https://rmbench.github.io/) <!-- survey-ref:249 -->

- EmbodiedBench: Comprehensive Benchmarking Multi-modal Large Language Models for Vision-Driven Embodied Agents [[ICML2025]](https://arxiv.org/abs/2502.09560) [[Code]](https://github.com/EmbodiedBench/EmbodiedBench) ![GitHub stars](https://img.shields.io/github/stars/EmbodiedBench/EmbodiedBench.svg?style=social&label=Star&maxAge=2592000) [[Project]](https://embodiedbench.github.io/) <!-- survey-ref:248 -->

- VLABench: A Large-Scale Benchmark for Language-Conditioned Robotics Manipulation with Long-Horizon Reasoning Tasks [[ICCV2025]](https://arxiv.org/abs/2412.18194) [[Code]](https://github.com/OpenMOSS/VLABench) ![GitHub stars](https://img.shields.io/github/stars/OpenMOSS/VLABench.svg?style=social&label=Star&maxAge=2592000) [[Project]](https://vlabench.github.io/) <!-- survey-ref:247 -->

### Continual Learning and Self-Improvement

*Survey Section 6.1.4.*

- Compile Once, Run Cheap: Frozen, Portable Skills for Embodied Agents, and What Recursive Self-Improvement Adds [[arXiv2026]](https://arxiv.org/abs/2610.25114) <!-- survey-ref:230 -->

- EmbodiedCLBench: Evaluating Continual Learning for Self-Evolving Embodied Agents [[arXiv2026]](https://arxiv.org/abs/2610.13021) [[Code]](https://github.com/PKU-VaLuE-Lab/EmbodiedCLBench) ![GitHub stars](https://img.shields.io/github/stars/PKU-VaLuE-Lab/EmbodiedCLBench.svg?style=social&label=Star&maxAge=2592000) [[Project]](https://pku-value-lab.github.io/EmbodiedCLBench-homepage/) <!-- survey-ref:251 -->

- Flex-RSI: Benchmarking Recursive Self-Improvement of Frontier Agents [[arXiv2026]](https://arxiv.org/abs/2611.08946) <!-- survey-ref:228 -->

- Learning the Task or Learning the Verifier? Rethinking Criteria Exposure in Embodied Self-Improvement [[arXiv2026]](https://arxiv.org/abs/2611.08318) <!-- survey-ref:232 -->

- SEAR: Self-Evolving Agentic Robotics [[arXiv2026]](https://arxiv.org/abs/2610.18792) [[Code]](https://github.com/Self-Evolving-Agentic-Robotics/SEAR) ![GitHub stars](https://img.shields.io/github/stars/Self-Evolving-Agentic-Robotics/SEAR.svg?style=social&label=Star&maxAge=2592000) <!-- survey-ref:92 -->

- Waiting for Gödel: Do Self-Improving Agents Improve at Improving? [[arXiv2026]](https://arxiv.org/abs/2612.06167) <!-- survey-ref:231 -->

- Where Is Physical RSI Capability From? An Observational Scaling Law of LLM-as-Policy [[arXiv2026]](https://arxiv.org/abs/2610.26848) <!-- survey-ref:229 -->

- LIBERO: Benchmarking Knowledge Transfer for Lifelong Robot Learning [[NeurIPS2023]](https://arxiv.org/abs/2306.03310) [[Code]](https://github.com/Lifelong-Robot-Learning/LIBERO) ![GitHub stars](https://img.shields.io/github/stars/Lifelong-Robot-Learning/LIBERO.svg?style=social&label=Star&maxAge=2592000) <!-- survey-ref:239 -->

<p align="right">(<a href="#top">back to top</a>)</p>

## Open Challenges and Future Directions

The survey identifies four connected challenges and research directions: generalization, efficient control, sustained learning, and recursive self-improvement. See Section 6.2.

### Open Challenges

*Survey Section 6.2.1.*

- **Generalization and robustness:** maintain reliable perception, skill transitions, and outcome checks across unfamiliar objects, environments, contacts, and embodiments.
- **Real-time control and computational efficiency:** coordinate reasoning, verification, recovery, and low-level control under latency and compute constraints.
- **Data quality and continual learning:** obtain informative experience and reliable feedback while preserving prior skills.
- **Recursive self-improvement:** attribute subsequent learning gains to inherited mechanism revisions through controlled, independent evaluation.

- CRL-VLA: Continual Vision-Language-Action Learning [[arXiv2026]](https://arxiv.org/abs/2602.03445) <!-- survey-ref:10 -->

- RoboHarness: Memory-Driven Orchestration of Heterogeneous Robot Policies for Long-Horizon Planning [[arXiv2026]](https://arxiv.org/abs/2607.18060) <!-- survey-ref:22 -->

- Towards Human-like Physical Intelligence: Lifelong Vision-Language-Action Learning for Robotic Manipulation [[arXiv2026]](https://arxiv.org/abs/2607.14852) <!-- survey-ref:11 -->

- π∗0.6: a VLA That Learns From Experience [[arXiv2025]](https://arxiv.org/abs/2511.14759) <!-- survey-ref:13 -->

### Future Directions

*Survey Section 6.2.2.*

- **Generalization and closed-loop control:** combine transferable skills with physical constraints, skill preconditions, outcome checks, and calibrated predictive uncertainty.
- **Adaptive computation and asynchronous control:** use event-triggered observation and replanning, and interrupt outdated action plans.
- **Autonomous data collection and continual learning:** target capability gaps, validate generated experience, and evaluate cross-robot transfer and retention.
- **Recursive self-improvement:** retain validated revisions to experience selection, training strategies, and update rules, then test their effects in subsequent learning cycles.

- Autonomous Improvement of Instruction Following Skills via Foundation Models [[CoRL2024]](https://arxiv.org/abs/2407.20635) [[Project]](https://soar-autonomous-improvement.github.io/) <!-- survey-ref:142 -->

- AutoRT: Embodied Foundation Models for Large Scale Orchestration of Robotic Agents [[arXiv2024]](https://arxiv.org/abs/2401.12963) <!-- survey-ref:252 -->

- RoboGen: Towards Unleashing Infinite Data for Automated Robot Learning via Generative Simulation [[ICML2024]](https://arxiv.org/abs/2311.01455) [[Code]](https://github.com/Genesis-Embodied-AI/RoboGen) ![GitHub stars](https://img.shields.io/github/stars/Genesis-Embodied-AI/RoboGen.svg?style=social&label=Star&maxAge=2592000) [[Project]](https://robogen-ai.github.io/) <!-- survey-ref:12 -->

<p align="right">(<a href="#top">back to top</a>)</p>
