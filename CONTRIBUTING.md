# Contributing to OpenSpace Lab · PhysicalRSI

We welcome contributions that help researchers study agentic robotic manipulation, robot learning, and recursive self-improvement.

## Pull Requests

1. Fork the repository and create a branch from `main`.
2. Check whether the work is already listed. Add official paper, code, and project links whenever available.
3. Preserve the paper's title and named methods. Use short venue names such as `CVPR`, `ICCV`, `CoRL`, `RSS`, `ICML`, `ICLR`, and `NeurIPS`. For conferences, use the conference year rather than the later proceedings-publication year.
4. Add or update one record in `data/references.json`. Use a new unique integer `id` for new records. Keep the original `source_ref` only when the item occurs in the supplied survey.
5. Add its ID to the relevant section or sections in `data/taxonomy.json`. Preserve each topic's `source_section` mapping to the survey. Mark additional cross-topic entries in `cross_topic_refs`; do not duplicate a paper within one subsection. Shared execution mechanisms are a cross-cutting theme across the three agentic architectural patterns.
6. Regenerate `papers.md` and the README's paper navigation:

   ```bash
   python scripts/build_catalog.py
   python scripts/build_catalog.py --check
   ```

7. Include the source-data and generated Markdown changes in the same pull request. Describe the addition or correction and provide its primary source.

The generated entries follow this format:

```markdown
- Paper Title [[VenueYear]](paper-url) [[Code]](official-code-url) ![GitHub stars](https://img.shields.io/github/stars/Owner/Repository.svg?style=social&label=Star&maxAge=2592000) [[Project]](official-project-url)
```

Code, star badges, and project links are optional. Use a direct publication, preprint, or original technical-material URL. Do not present a search-results page as a paper link. Label project releases, industry reports, and media reports according to their source type. A code link should identify the author's implementation or an explicitly identified official repository.

## Resources

Learning materials, workshops, talks, datasets, and challenges are maintained in `README.md`. Link to the course, organizer, author, or benchmark provider. Identify the event year and distinguish archival events from current programs.

## Issues

Use issues to suggest additions, report incorrect metadata or links, and discuss classification. Include the paper title, a primary URL, the proposed category, and a short explanation. You can suggest a resource without editing the repository.

## Scope and Evidence

The collection covers fixed-base and mobile manipulation, including VLA and WAM models, agentic architectures, data engines, adaptation, memory, skills, programs, lifelong learning, and evaluation.

Placement in the RSI section identifies a contribution to the research pathway. It does not establish that a system has demonstrated recursive self-improvement. Distinguish execution-time adaptation, retained capability gains, and validated improvements to subsequent learning mechanisms.

## License

Contributions to the repository's curation files and scripts are licensed under its MIT license. Do not upload third-party papers, datasets, or figures without permission; link to their original sources.
