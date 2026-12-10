# 风格与分类校验记录

校验依据：用户提供的综述 PDF，以及 [OpenDriveLab/End-to-end-Autonomous-Driving](https://github.com/OpenDriveLab/End-to-end-Autonomous-Driving) 的 README 和文献页。校验日期：2026 年 12 月 10 日。

## 风格一致性

| 项目 | 校验与处理 |
| --- | --- |
| 首页结构 | 保留 At a Glance、入门材料、活动、文献、基准、挑战、贡献、许可、联系共九个栏目；按要求删除 Citation |
| 文献格式 | 保留题名、会议或年份标签、论文链接、可选 Code/Project 链接和 GitHub Star 徽章 |
| 页面组织 | 保留 Markdown 列表、总览图、折叠内容、目录锚点和返回顶部 |
| 实验室标识 | 首页标题、顶部提示、文献页、贡献页、联系栏和本仓库版权信息突出 OpenSpace Lab |
| 本文作者与引用 | 删除首页作者名单、BibTeX、Citation 导航及 CITATION.cff；本文保留普通阅读入口 |
| 模板来源 | 保留 OpenDriveLab 来源说明及原版权声明 |

## 分类校验结果

逐节比较正文中的文献编号与分类记录。原有 29 个主题已覆盖各自正文讨论中的全部直接引用；其中 3 个主题额外提供跨章节索引。此次补齐第 6.2 节的两个主题，并明确 Shared Execution Mechanisms 的横切属性。

本版本包含 **252 条独立参考文献、11 个导航大类、31 个主题入口**。主文第二章的三个模型方向和第四章的三个学习方向展平为导航大类；Survey 是辅助入口，收录正文第五章引入的两篇相关观点文献。此导航层级不重新定义论文的章节或架构类别。

下表“直接引用数”对应该正文小节；跨章节索引保留在 `cross_topic_refs`，帮助读者从不同主题找到同一工作。相同文献出现在多个主题中属于交叉索引。

| 正文章节 | 仓库主题 | 直接引用数 | 额外跨章节索引 |
| --- | --- | ---: | --- |
| 2.1.1 | Action Tokenization and Autoregressive Modeling | 7 | — |
| 2.1.2 | Diffusion and Flow-Based Action Modeling | 14 | — |
| 2.1.3 | Latent Action Learning and Transfer | 5 | — |
| 2.1.4 | Reasoning-Augmented Action Modeling | 7 | — |
| 2.2.1 | Predictive Representation Learning for Control | 4 | — |
| 2.2.2 | Joint World-Action Modeling | 10 | — |
| 2.2.3 | Efficient World-Action Inference | 8 | — |
| 2.2.4 | Model-Based Planning and Action Evaluation | 5 | — |
| 2.3.1 | Integrated Reasoning-Action Models | 5 | — |
| 2.3.2 | Agent Control via Robot Interfaces | 13 | — |
| 2.3.3 | Hierarchical Agent-Policy Architectures | 24 | — |
| 2.3 (closing discussion) | Shared Execution Mechanisms (Cross-Cutting) | 6 | [7], [8], [22], [103] |
| 3.1 | Asset Generation | 10 | — |
| 3.2 | Scene Generation | 11 | — |
| 3.3 | Task Generation | 6 | — |
| 3.4 | Environment Generation | 4 | — |
| 4.1.1 | Policy Post-Training | 19 | [252] |
| 4.1.2 | Test-Time Training and Adaptation | 6 | — |
| 4.2.1 | Experience Memory and Knowledge Consolidation | 5 | — |
| 4.2.2 | Skill Acquisition and Program Learning | 12 | — |
| 4.3.1 | Continual Reinforcement Learning | 3 | — |
| 4.3.2 | Capability Retention and Cross-Task Transfer | 13 | — |
| 5.1 | Evolution of Skills, Policies, and Harnesses | 15 | — |
| 5.2 | Evolution of Training Experience | 18 | — |
| 5.3 | Evolution of Learning Mechanisms | 19 | — |
| 6.1.1 | Manipulation Capabilities | 5 | — |
| 6.1.2 | Generalization and Robustness | 6 | — |
| 6.1.3 | Agentic Execution and Recovery | 5 | — |
| 6.1.4 | Continual Learning and Self-Improvement | 2 | [228], [229], [230], [231], [232], [239] |
| 6.2.1 | Open Challenges | 4 | — |
| 6.2.2 | Future Directions | 3 | — |

## 本次完善

- Shared Execution Mechanisms 标注为 Cross-Cutting，对应第 2.3 节末尾的共享执行机制讨论；三类 Agentic 架构维持不变。
- Evaluation and Benchmarks 使用正文第 6.1 节的标题。
- 补充第 6.2.1 节 Open Challenges 和第 6.2.2 节 Future Directions，覆盖正文的四项挑战和四项研究方向，并收录其直接引用。
- 所有主题保留正文章节标识，方便后续随综述修订更新。

本次校验确认了本地文件、目录跳转、文献覆盖和生成结果的一致性。外部论文与项目入口可能随发布方迁移；此记录不代表所有外链均经过实时可用性测试。

原始 PDF 保持输入稿内容，其中的作者名单仍属于该输入版本。仓库页面和引用文件不再发布这份未定稿名单。
