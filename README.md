> [!IMPORTANT]
> 🌟 **OpenSpace Lab** · [Survey](./docs/survey.pdf) · [Paper Collection](./papers.md) · [Reference Index](./reference-index.md)

<a id="top"></a>

# OpenSpace Lab · Agentic Embodied AI

> [**Agentic Embodied AI: Towards Recursive Self-Improvement of Physical Intelligence**](./docs/survey.pdf)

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

Our survey reviews how robots plan and execute manipulation tasks, collect experience, and learn from interaction. It covers embodied models and architectures, agentic data engines, learning and adaptation, and recursive self-improvement (RSI).

The framework distinguishes persistent changes in robot capabilities from changes in learning mechanisms. The key question for RSI is whether a revised mechanism improves learning in subsequent cycles under comparable conditions.

<br/>

[![Overview of agentic embodied AI: models and architectures, data engines, learning and adaptation, and recursive self-improvement](assets/overview.png)](./docs/overview.pdf)

<br/>

[![Technical roadmap of VLA, WAM, agentic architectures, and pathways toward robotic RSI](assets/roadmap.png)](./docs/roadmap.pdf)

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

[All papers](./papers.md) · [Survey references (233)](./reference-index.md) · [Technical blogs, news and releases](./papers.md#online)

- [Scope and Comparison with Existing Surveys](papers.md#sec-1-2)
- [Vision–Language–Action Models](papers.md#sec-2-1)
  - [Action Tokenization and Autoregressive Modeling](papers.md#sec-2-1-1)
  - [Diffusion and Flow-Based Action Modeling](papers.md#sec-2-1-2)
  - [Latent Action Learning and Transfer](papers.md#sec-2-1-3)
  - [Reasoning-Augmented Action Modeling](papers.md#sec-2-1-4)
- [World–Action Models](papers.md#sec-2-2)
  - [Predictive Representation Learning for Control](papers.md#sec-2-2-1)
  - [Joint World–Action Modeling](papers.md#sec-2-2-2)
  - [Efficient World–Action Inference](papers.md#sec-2-2-3)
  - [Model-Based Planning and Action Evaluation](papers.md#sec-2-2-4)
- [Agentic Models and Architectures](agentic-architectures.md)
  - [Integrated Reasoning–Action Models](agentic-architectures.md#sec-2-3-1)
  - [Agent Control via Robot Interfaces](agentic-architectures.md#sec-2-3-2)
  - [Hierarchical Agent–Policy Architectures](agentic-architectures.md#sec-2-3-3)
  - [Shared Execution Mechanisms](agentic-architectures.md#sec-2-3-x)
- [Agentic Data Engines for Embodied AI](papers.md#sec-3)
  - [Asset Generation](papers.md#sec-3-1)
  - [Scene Generation](papers.md#sec-3-2)
  - [Task Generation](papers.md#sec-3-3)
  - [Environment Generation](papers.md#sec-3-4)
- [Policy Learning and Adaptation](papers.md#sec-4-1)
  - [Policy Post-Training](papers.md#sec-4-1-1)
  - [Test-Time Training and Adaptation](papers.md#sec-4-1-2)
- [Memory, Skill, and Program Learning](papers.md#sec-4-2)
  - [Experience Memory and Knowledge Consolidation](papers.md#sec-4-2-1)
  - [Skill Acquisition and Program Learning](papers.md#sec-4-2-2)
- [Continual and Lifelong Robot Learning](papers.md#sec-4-3)
  - [Continual Reinforcement Learning](papers.md#sec-4-3-1)
  - [Capability Retention and Cross-Task Transfer](papers.md#sec-4-3-2)
- [Toward Recursive Self-Improvement](robotic-self-improvement.md)
  - [A Unified Framework for Self-Improvement](robotic-self-improvement.md#sec-5-1)
  - [Evolution of Embodied Capabilities](robotic-self-improvement.md#sec-5-2)
  - [Evolution of Learning Experience](robotic-self-improvement.md#sec-5-3)
  - [Evolution of Improvement Mechanisms](robotic-self-improvement.md#sec-5-4)
- [Benchmarks and Evaluation Protocols](papers.md#sec-6-1)
  - [Manipulation Capabilities](papers.md#sec-6-1-1)
  - [Generalization and Robustness](papers.md#sec-6-1-2)
  - [Agentic Execution and Recovery](papers.md#sec-6-1-3)
  - [Continual Learning and Self-Improvement](papers.md#sec-6-1-4)
- [Open Challenges and Future Directions](papers.md#sec-6-2)
  - [Open Challenges](papers.md#sec-6-2-1)
  - [Future Directions](papers.md#sec-6-2-2)
- [Technical Blogs, News & Project Releases](papers.md#online)

<p align="right">(<a href="#top">back to top</a>)</p>

## Benchmarks and Datasets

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

[Section VI of the survey](./docs/survey.pdf#page=12) covers task success, failure recovery, skill retention, and transfer. Evaluating RSI requires comparing the original and revised learning procedures under matched interaction and computation budgets.

<p align="right">(<a href="#top">back to top</a>)</p>

## Competitions / Challenges

- [BEHAVIOR Challenge 2026](https://behavior.stanford.edu/challenge/index.html), long-horizon household manipulation
- [CVPR 2026 RoboTwin Track Leaderboard](https://huggingface.co/spaces/open-gigaai/CVPR-2026-RoboTwin-Track-LeaderBoard), bimanual manipulation
- [BEHAVIOR Challenge 2025](https://behavior.stanford.edu/challenge/archive/2025/call_for_participation.html), NeurIPS 2025
- [SAPIEN Manipulation Skill Challenge 2021](https://sapien.ucsd.edu/challenges/maniskill/2021/), the original ManiSkill challenge

<p align="right">(<a href="#top">back to top</a>)</p>

## Contributing

See the [contribution guidelines](./CONTRIBUTING.md) to suggest papers, add resources, or report corrections.

<p align="right">(<a href="#top">back to top</a>)</p>

## License

The repository's curation files and supporting scripts are released under the [MIT license](./LICENSE). The survey manuscript, its figures, and linked papers, datasets, and software retain their respective authors' rights and licenses.

<p align="right">(<a href="#top">back to top</a>)</p>

## Contact

**OpenSpace Lab** · [ruiqi.song@ia.ac.cn](mailto:ruiqi.song@ia.ac.cn)

<p align="right">(<a href="#top">back to top</a>)</p>
