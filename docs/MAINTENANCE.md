# 仓库使用与维护

本版本由 OpenSpace Lab 维护，基于 2026 年 12 月 10 日提供的综述 PDF。首页沿用 OpenDriveLab/End-to-end-Autonomous-Driving 的列表式结构、文献条目格式、折叠区块和返回顶部导航；按当前要求移除本文的 Citation 栏目。仓库名与论文首页中的项目地址一致：`ruiqi-song/PhysicalRSI`。

## 上传方式

将 `PhysicalRSI` 文件夹内部的全部内容上传到 GitHub 仓库根目录，保留 `assets/`、`docs/`、`data/` 和 `scripts/` 的相对路径。推荐默认分支为 `main`。无需部署网站，GitHub 会直接显示首页和文献页。

建议的 About 描述：

> OpenSpace Lab resources for Agentic Embodied AI: models, data engines, robot learning, and recursive self-improvement.

建议的 Topics：`embodied-ai`、`robotic-manipulation`、`vision-language-action`、`world-action-models`、`robot-learning`、`recursive-self-improvement`、`survey`。

## 内容对应关系

| 文件 | 维护内容 |
| --- | --- |
| `README.md` | 首页简介、OpenSpace Lab 标识、课程、活动、基准、数据集、挑战与联系方式 |
| `papers.md` | 自动生成的分类文献列表 |
| `assets/overview.png` | 综述 Fig. 1 的高清导出 |
| `assets/roadmap.png` | 综述 Fig. 2 的高清导出 |
| `docs/survey.pdf` | 当前输入的综述原文件 |
| `data/references.json` | 每条文献的唯一记录、原始引文、论文链接及可选代码/项目链接 |
| `data/taxonomy.json` | 文献与分类的多对多映射 |
| `scripts/build_catalog.py` | 同步生成文献页和首页分类导航，只需 Python 标准库 |
| `docs/CLASSIFICATION.md` | 风格校验结果及分类与正文章节的对应表 |
| `CONTRIBUTING.md` | 收录规范和 PR 流程 |

## 文献口径

本版本完整覆盖输入综述的 252 条参考文献与资料，共 11 个导航大类、31 个主题入口。分类遵循最新正文，并允许同篇工作在不同主题下出现。各主题的 `source_section` 标明正文章节，`cross_topic_refs` 标明从其他章节补充的相关入口。完整对应关系见 [分类校验记录](./CLASSIFICATION.md)。

为便于 GitHub 导航，文献页将正文的部分二级标题展平为导航大类。Shared Execution Mechanisms 明确标注为三类 Agentic 架构共享的横切机制。新增第 6.2 节的 Open Challenges 和 Future Directions，分别概述正文的四项挑战和四项研究方向。

正文提供的 arXiv 编号直接用于建立文献入口；其余入口根据论文题名和原始发布页面补全。代码链接与项目主页分开记录，未列代码链接不代表该工作一定未开源。资料中保留技术报告、项目发布和媒体报道的类型标签。

部分 CoRL 论文的 PMLR 出版年晚于会议年，本版本列表标签采用会议年；原始引文保存在 `reference` 字段中。论文编号用于对应本次输入版本，不应当作跨版本永久编号。`id` 用于内部稳定索引，新文献使用新的唯一编号。

`link_source` 记录文献入口来自输入参考文献还是外部原始资料；它不代表所有外链均通过实时可用性测试。外部项目可能迁移或限制访问。

## 日常更新

1. 修改 `data/references.json` 中的文献记录，并在 `data/taxonomy.json` 中配置分类。保留 `source_section` 对应关系，跨章节补充条目同时登记到 `cross_topic_refs`。
2. 执行 `python scripts/build_catalog.py`，同步更新 `papers.md` 和首页 Paper Collection 导航。
3. 执行 `python scripts/build_catalog.py --check`，检查生成结果是否一致。
4. 首页课程、活动、数据集和挑战可直接编辑。不要手工修改 `PAPER-TOC:START` 与 `PAPER-TOC:END` 之间的内容。

论文目前链接到包内 PDF。本文作者尚未确定，因此首页不展示作者名单，仓库不提供本文的 BibTeX、Citation 栏目或 `CITATION.cff`。其他收录论文的文献信息保持完整。正式发布后可再补充本文的作者和引用信息。

文献条目的 Star 徽章来自 Shields.io，会在 GitHub 页面加载时显示对应仓库的关注数量。它不是论文质量评价。

## 署名与素材

首页标题、顶部提示、文献页和联系栏突出 OpenSpace Lab；联系邮箱沿用输入 PDF。原始 PDF 保持不变，其中仍包含输入稿的作者信息，正式公开前可替换为定稿。模板来源及原有版权声明已保留。随附论文和图片不自动适用仓库整理文件的 MIT 许可。
