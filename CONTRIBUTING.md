# Contributing to PhysicalRSI

[Home](README.md) · [Paper Collection](papers.md) · [Reference Index](reference-index.md)

## Suggest a resource

Open an issue or pull request with the title, a primary source, and the relevant topic. For corrections, include the current entry and a link supporting the change.

## Add a paper

1. Check [references.json](data/references.json) for an existing title or arXiv identifier. Assign each new work a unique integer `id`.
2. Include the publication venue, year, date, and primary URL. Add official code and project links when available.
3. Use `source_ref` for the citation number in the [survey](docs/survey.pdf). For uncited works, set `source_ref`, `bibtex_key`, and `reference_page` to `null` and use empty arrays for `sections` and `tables`.
4. Add the ID to each relevant subsection in [taxonomy.json](data/taxonomy.json). List technical blogs, news, and project releases under [Online sources](papers.md#online).

## Dates

Lists are sorted by `date` (YYYY-MM-DD), newest first. Use the first arXiv submission date in UTC or the publication date for other sources. Record the basis and source in `date_basis` and `date_source`. Conference dates and repository creation dates are identified separately in the data.

## Build and check

Run the following commands from the repository root with Python 3.9 or later.

```bash
python3 scripts/build_catalog.py
python3 scripts/build_catalog.py --check
```

The script uses the Python standard library. It updates the paper directory in [README.md](README.md), the reading lists, and the reference index. Commit the data and updated pages together. Edit courses, talks, benchmarks, and challenges directly in the README.

## License

The [MIT license](LICENSE) covers the catalog and scripts. Third-party publications, datasets, and software retain their respective licenses.
