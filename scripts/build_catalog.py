#!/usr/bin/env python3
"""Build the topic catalogue and its README navigation using only the standard library."""
import argparse
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BACK = '<p align="right">(<a href="#top">back to top</a>)</p>'
BEGIN, END = '<!-- PAPER-TOC:START -->', '<!-- PAPER-TOC:END -->'

def slug(title):
    return re.sub(r'[^\w\- ]', '', title.lower()).replace(' ', '-')

def render_entry(paper):
    title = paper['title'].replace('&', '&amp;')
    line = f'- {title} [[{paper["label"]}]]({paper["paper_url"]})'
    code = paper.get('code_url')
    if code and code != paper['paper_url']:
        line += f' [[Code]]({code})'
    if code:
        match = re.fullmatch(r'https://github\.com/([^/]+)/([^/]+)/?', code)
        if match:
            repo = '/'.join(match.groups())
            line += f' ![GitHub stars](https://img.shields.io/github/stars/{repo}.svg?style=social&label=Star&maxAge=2592000)'
    project = paper.get('project_url')
    if project and project != paper['paper_url']:
        line += f' [[Project]]({project})'
    return line + f' <!-- survey-ref:{paper["id"]} -->'

def build():
    papers = json.loads((ROOT / 'data/references.json').read_text())
    taxonomy = json.loads((ROOT / 'data/taxonomy.json').read_text())
    by_id = {p['id']: p for p in papers}
    if len(by_id) != len(papers):
        raise ValueError('Duplicate reference IDs')
    if any(not p.get('title') or not p.get('paper_url') for p in papers):
        raise ValueError('A reference is missing its title or primary URL')
    covered = set()
    toc = []
    headings = []
    for group in taxonomy:
        toc.append(f'- [{group["title"]}](#{slug(group["title"])})')
        headings.append(group['title'])
        for section in group.get('sections', []):
            toc.append(f'  - [{section["title"]}](#{slug(section["title"])})')
            headings.append(section['title'])
    duplicates = [s for s, n in Counter(map(slug, headings)).items() if n > 1]
    if duplicates:
        raise ValueError(f'Duplicate heading anchors: {duplicates}')
    out = [
        '<a id="top"></a>', '', '# Paper Collection', '',
        'An **OpenSpace Lab** collection accompanying [Agentic Embodied AI: Towards Recursive Self-Improvement of Physical Intelligence](./docs/survey.pdf).', '',
        f'The collection covers all **{len(papers)} references** in the survey and follows its model, data, learning, self-improvement, evaluation, and future-direction themes. Section labels map topics to the manuscript. A reference may appear in more than one topic. Entries are ordered by the cited publication or release year, newest first. Technical material, project releases, and media reports are labeled separately from research papers.', '',
        '\n'.join(toc), '',
    ]
    entry_count = 0
    for group in taxonomy:
        out += ['## ' + group['title'], '']
        if group.get('intro'):
            out += [group['intro'], '']
        sections = group.get('sections') or [group]
        for section in sections:
            if sections != [group]:
                out += ['### ' + section['title'], '']
                if section.get('source_section'):
                    out += [f'*Survey Section {section["source_section"]}.*', '']
                if section.get('intro'):
                    out += [section['intro'], '']
            ids = section.get('refs', [])
            cross_refs = section.get('cross_topic_refs', [])
            if set(cross_refs) - set(ids):
                raise ValueError(f'Cross-topic references must be included in {section["title"]}')
            if len(ids) != len(set(ids)):
                raise ValueError(f'Duplicate entries within {section["title"]}')
            if set(ids) - by_id.keys():
                raise ValueError(f'Unknown reference IDs: {set(ids) - by_id.keys()}')
            covered.update(ids)
            for rid in sorted(ids, key=lambda k: (-by_id[k]['year'], by_id[k]['title'].casefold())):
                out += [render_entry(by_id[rid]), '']
                entry_count += 1
        out += [BACK, '']
    missing = by_id.keys() - covered
    if missing:
        raise ValueError(f'Unclassified references: {sorted(missing)}')
    readme = (ROOT / 'README.md').read_text()
    if readme.count(BEGIN) != 1 or readme.count(END) != 1:
        raise ValueError('README requires one generated navigation region')
    readme_toc = '\n'.join(toc).replace('](#', '](./papers.md#')
    readme = re.sub(re.escape(BEGIN) + r'.*?' + re.escape(END), lambda _: BEGIN + '\n' + readme_toc + '\n' + END, readme, flags=re.S)
    return '\n'.join(out), readme, len(papers), entry_count, len(taxonomy), len(headings) - len(taxonomy)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Check that generated files match the source records without writing')
    args = parser.parse_args()
    papers, readme, count, entries, categories, subcategories = build()
    expected = {'papers.md': papers, 'README.md': readme}
    if args.check:
        stale = [name for name, content in expected.items() if not (ROOT / name).exists() or (ROOT / name).read_text() != content]
        if stale:
            raise SystemExit('Regenerate files: ' + ', '.join(stale))
    else:
        for name, content in expected.items():
            (ROOT / name).write_text(content)
    print(f'{count} unique source references; {entries} topic entries; {categories} categories; {subcategories} subcategories.')

if __name__ == '__main__':
    main()
