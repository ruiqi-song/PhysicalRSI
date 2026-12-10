> [!IMPORTANT]
> 🌟 **OpenSpace Lab** · Explore our [paper collection](./papers.md) and help grow the open resources for agentic embodied AI!

<a id="top"></a>

# OpenSpace Lab · Agentic Embodied AI

> **A research resource for agentic robotic manipulation and physical self-improvement.** We collect research papers, open-source projects, learning materials, benchmarks, datasets, workshops, and challenges.

## Table of Contents

- [At a Glance](#at-a-glance)
- [Learning Materials for Beginners](#learning-materials-for-beginners)
- [Workshops and Talks](#workshops-and-talks)
- [Paper Collection](#paper-collection)
- [Benchmarks and Datasets](#benchmarks-and-datasets)
- [Competitions / Challenges](#competitions--challenges)
- [Contributing](#contributing)
- [License](#license)
- [Contact](#contact)

## At a Glance

Foundation models increasingly connect task-level reasoning with robot action generation, physical prediction, and learning from interaction. Reliable manipulation requires coordinating these capabilities through task-state tracking, execution feedback, memory, and recovery. Our survey reviews agentic robotic manipulation across fixed-base and mobile settings, covering embodied models and architectures, agentic data engines, learning and adaptation, and pathways toward recursive self-improvement (RSI).

We distinguish adaptation during execution, persistent capability gains, and improvements to the mechanisms that govern subsequent learning. The survey also examines benchmarks and evaluation protocols, generalization and robustness, real-time control, computational efficiency, data quality, and capability retention.

> [**Agentic Embodied AI: Towards Recursive Self-Improvement of Physical Intelligence**](./docs/survey.pdf)

<br/>

![Overview of agentic embodied AI: models and architectures, data engines, learning and adaptation, and recursive self-improvement](assets/overview.png)

<br/>

<details>
<summary>Technical roadmap and representative benchmarks</summary>

![Technical roadmap of VLA, WAM, agentic architectures, and pathways toward robotic RSI](assets/roadmap.png)

</details>

If you find useful related materials, please email us or open a pull request!

<p align="right">(<a href="#top">back to top</a>)</p>

## Learning Materials for Beginners

**Online Courses**

- [CS 224R: Deep Reinforcement Learning](https://cs224r.stanford.edu/), Stanford University
- [CS 285: Deep Reinforcement Learning](https://rll.berkeley.edu/deeprlcourse/), University of California, Berkeley
- [Underactuated Robotics](https://underactuated.csail.mit.edu/), Russ Tedrake, Massachusetts Institute of Technology
- [The Hugging Face Robotics Course](https://huggingface.co/learn/robotics-course/en/unit0/1), hands-on robot learning with LeRobot

**Practical Resources**

- [LeRobot Documentation](https://huggingface.co/docs/lerobot/main/en/index), robot datasets, policy training, and deployment
- [OpenVLA](https://github.com/openvla/openvla), an open vision-language-action model
- [OpenVLA-OFT](https://github.com/moojink/openvla-oft), VLA fine-tuning and efficient action prediction
- [openpi](https://github.com/Physical-Intelligence/openpi), Physical Intelligence robot policies
- [ManiSkill Documentation](https://maniskill.readthedocs.io/en/latest/index.html), simulation and manipulation policy learning

<p align="right">(<a href="#top">back to top</a>)</p>

## Workshops and Talks

**Workshops (recent years)**

- [CVPR 2026] [Foundation Models Meet Embodied Agents](https://foundation-models-meet-embodied-agents.github.io/cvpr2026/)
- [NeurIPS 2026] [Continual Learning in the Era of Foundation Models and Embodied Agents](https://neurips26-cl4fmagents.github.io/)
- [CoRL 2026] [Robot Learning Workshop Program](https://2026.corl.org/program/workshops/)

**Workshops (previous years)**

<details>
<summary>Earlier workshops and programs</summary>

- [CVPR 2025] [Foundation Models Meet Embodied Agents](https://foundation-models-meet-embodied-agents.github.io/cvpr2025/)
- [RSS 2025] [Continual Robot Learning from Humans](https://continual-robot-learning-from-humans.github.io/)
- [CoRL 2025] [Robot Learning Workshop Program](https://2025.corl.org/program/workshops)

</details>

<br/>

**Talks**

<details>
<summary>Lecture videos and workshop recordings</summary>

- [Stanford CS 224R Lecture Videos](https://www.youtube.com/playlist?list=PLoROMvodv4rPwxE0ONYRa_itZFdaKCylL), Deep Reinforcement Learning, Spring 2025
- [Continual Robot Learning from Humans: Workshop Recordings](https://www.youtube.com/playlist?list=PL-W7GHDdKox5wEw4jNfjhjyFehm7sZ2xw), RSS 2025
- [Foundation Models Meet Embodied Agents: Invited Talk Program](https://foundation-models-meet-embodied-agents.github.io/cvpr2026/), CVPR 2026

</details>

<p align="right">(<a href="#top">back to top</a>)</p>

## Paper Collection

We organize the literature by the survey's model, data, learning, self-improvement, evaluation, and future-direction themes. Please refer to [this page](./papers.md) for the full collection and the [survey paper](./docs/survey.pdf) for detailed discussions. The collection includes all **252 references** from the manuscript; section labels connect each topic to the corresponding discussion, and cross-topic entries provide multiple ways to find the same work.

<!-- PAPER-TOC:START -->
- [Survey](./papers.md#survey)
- [Vision-Language-Action Models](./papers.md#vision-language-action-models)
  - [Action Tokenization and Autoregressive Modeling](./papers.md#action-tokenization-and-autoregressive-modeling)
  - [Diffusion and Flow-Based Action Modeling](./papers.md#diffusion-and-flow-based-action-modeling)
  - [Latent Action Learning and Transfer](./papers.md#latent-action-learning-and-transfer)
  - [Reasoning-Augmented Action Modeling](./papers.md#reasoning-augmented-action-modeling)
- [World Action Models](./papers.md#world-action-models)
  - [Predictive Representation Learning for Control](./papers.md#predictive-representation-learning-for-control)
  - [Joint World-Action Modeling](./papers.md#joint-world-action-modeling)
  - [Efficient World-Action Inference](./papers.md#efficient-world-action-inference)
  - [Model-Based Planning and Action Evaluation](./papers.md#model-based-planning-and-action-evaluation)
- [Agentic Models and Architectures](./papers.md#agentic-models-and-architectures)
  - [Integrated Reasoning-Action Models](./papers.md#integrated-reasoning-action-models)
  - [Agent Control via Robot Interfaces](./papers.md#agent-control-via-robot-interfaces)
  - [Hierarchical Agent-Policy Architectures](./papers.md#hierarchical-agent-policy-architectures)
  - [Shared Execution Mechanisms (Cross-Cutting)](./papers.md#shared-execution-mechanisms-cross-cutting)
- [Agentic Data Engines](./papers.md#agentic-data-engines)
  - [Asset Generation](./papers.md#asset-generation)
  - [Scene Generation](./papers.md#scene-generation)
  - [Task Generation](./papers.md#task-generation)
  - [Environment Generation](./papers.md#environment-generation)
- [Policy Learning and Adaptation](./papers.md#policy-learning-and-adaptation)
  - [Policy Post-Training](./papers.md#policy-post-training)
  - [Test-Time Training and Adaptation](./papers.md#test-time-training-and-adaptation)
- [Memory, Skill, and Program Learning](./papers.md#memory-skill-and-program-learning)
  - [Experience Memory and Knowledge Consolidation](./papers.md#experience-memory-and-knowledge-consolidation)
  - [Skill Acquisition and Program Learning](./papers.md#skill-acquisition-and-program-learning)
- [Continual and Lifelong Robot Learning](./papers.md#continual-and-lifelong-robot-learning)
  - [Continual Reinforcement Learning](./papers.md#continual-reinforcement-learning)
  - [Capability Retention and Cross-Task Transfer](./papers.md#capability-retention-and-cross-task-transfer)
- [Toward Recursive Self-Improvement](./papers.md#toward-recursive-self-improvement)
  - [Evolution of Skills, Policies, and Harnesses](./papers.md#evolution-of-skills-policies-and-harnesses)
  - [Evolution of Training Experience](./papers.md#evolution-of-training-experience)
  - [Evolution of Learning Mechanisms](./papers.md#evolution-of-learning-mechanisms)
- [Evaluation and Benchmarks](./papers.md#evaluation-and-benchmarks)
  - [Manipulation Capabilities](./papers.md#manipulation-capabilities)
  - [Generalization and Robustness](./papers.md#generalization-and-robustness)
  - [Agentic Execution and Recovery](./papers.md#agentic-execution-and-recovery)
  - [Continual Learning and Self-Improvement](./papers.md#continual-learning-and-self-improvement)
- [Open Challenges and Future Directions](./papers.md#open-challenges-and-future-directions)
  - [Open Challenges](./papers.md#open-challenges)
  - [Future Directions](./papers.md#future-directions)
<!-- PAPER-TOC:END -->

<p align="right">(<a href="#top">back to top</a>)</p>

## Benchmarks and Datasets

> Evaluate task completion, execution reliability, generalization, and the cost of improvement. For self-improvement, distinguish gains in robot capabilities from improvements in subsequent learning.

**Manipulation and Long-Horizon Control**

- [RLBench](https://github.com/stepjam/RLBench), diverse manipulation tasks
- [ManiSkill3](https://github.com/mani-skill/ManiSkill), GPU-parallel robot simulation
- [CALVIN](https://github.com/mees/calvin), language-conditioned long-horizon task sequences
- [LIBERO](https://github.com/Lifelong-Robot-Learning/LIBERO), knowledge transfer and lifelong robot learning
- [RoboTwin 2.0](https://robotwin-platform.github.io/), bimanual manipulation and structured domain randomization

**Generalization and Sim-to-Real Evaluation**

- [RoboCasa365](https://github.com/robocasa/robocasa), household manipulation across tasks and environments
- [BEHAVIOR-1K](https://behavior.stanford.edu/), everyday activities in realistic simulation
- [RobotWorld](https://arxiv.org/abs/2610.10409), robot-use agents across tasks and embodiments
- [Colosseum V2](https://colosseum-v2.github.io/), visual, language, and action perturbations
- [SimplerEnv](https://simpler-env.github.io/), simulation evaluation of real-world robot policies
- [RoboDojo](https://robodojo-benchmark.com/), unified simulation and real-world evaluation

**Agentic Execution, Memory, and Recovery**

- [VLABench](https://vlabench.github.io/), knowledge use and long-horizon reasoning
- [EmbodiedBench](https://embodiedbench.github.io/), perception and planning across action levels
- [CaP-X / CaP-Bench](https://github.com/capgym/cap-x), robot coding agents and interface abstractions
- [RMBench](https://rmbench.github.io/), memory-dependent manipulation
- [LIBERO-RECOVER](https://liulin815.github.io/LIBERO-Recovery/), recovery from execution failures

**Continual Learning and Self-Improvement**

- [EmbodiedCLBench](https://github.com/PKU-VaLuE-Lab/EmbodiedCLBench), continual learning and compositional transfer
- [SEAR](https://github.com/Self-Evolving-Agentic-Robotics/SEAR), embodied agent improvement under explicit budgets
- [Flex-RSI](https://arxiv.org/abs/2611.08946), controlled evaluation of harness revisions
- [PhysRSI-eval](https://arxiv.org/abs/2610.26848), improvement efficiency and inheritance effects

<details>
<summary>Real-world robot datasets</summary>

- [Open X-Embodiment](https://github.com/google-deepmind/open_x_embodiment), data from multiple robot embodiments
- [DROID](https://droid-dataset.github.io/), in-the-wild manipulation demonstrations
- [BridgeData V2](https://rail-berkeley.github.io/bridgedata/), diverse robot manipulation demonstrations
- [RoboMIND](https://huggingface.co/datasets/x-humanoid-robomind/RoboMIND), multi-embodiment robot manipulation data

</details>

<br/>

**Evaluation Protocols**

Report held-out task performance, first-attempt and recovery-assisted success, subgoal completion, execution time, and human interventions. Continual learning requires retention and transfer tests. Assess proposed learning-mechanism revisions in separate subsequent learning cycles, starting from matched policies and skill libraries under matched interaction and computation budgets, with independent outcome checks. See Section 6 of the [survey](./docs/survey.pdf).

<p align="right">(<a href="#top">back to top</a>)</p>

## Competitions / Challenges

- [BEHAVIOR Challenge 2026](https://behavior.stanford.edu/challenge/index.html), long-horizon household manipulation
- [CVPR 2026 RoboTwin Track Leaderboard](https://huggingface.co/spaces/open-gigaai/CVPR-2026-RoboTwin-Track-LeaderBoard), bimanual manipulation
- [BEHAVIOR Challenge 2025](https://behavior.stanford.edu/challenge/archive/2025/call_for_participation.html), NeurIPS 2025
- [SAPIEN Manipulation Skill Challenge 2021](https://sapien.ucsd.edu/challenges/maniskill/2021/), the original ManiSkill challenge

<p align="right">(<a href="#top">back to top</a>)</p>

## Contributing

We welcome contributions of relevant papers, official implementations, datasets, benchmarks, talks, and corrections. Please read the [contributing guide](./CONTRIBUTING.md) before opening a pull request.

<p align="right">(<a href="#top">back to top</a>)</p>

## License

The repository's curation files and supporting scripts are released under the [MIT license](./LICENSE). The survey manuscript, its figures, and linked papers, datasets, and software retain their respective authors' rights and licenses.

The repository layout and resource-list format are adapted from [OpenDriveLab/End-to-end-Autonomous-Driving](https://github.com/OpenDriveLab/End-to-end-Autonomous-Driving). We thank its authors for the open research-resource template.

<p align="right">(<a href="#top">back to top</a>)</p>

## Contact

**OpenSpace Lab** maintains this resource collection. Contact: [ruiqi.song@ia.ac.cn](mailto:ruiqi.song@ia.ac.cn).

For paper suggestions, resource updates, or corrections, please open an issue or pull request in this repository.

<p align="right">(<a href="#top">back to top</a>)</p>
