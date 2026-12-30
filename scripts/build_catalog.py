#!/usr/bin/env python3
"""Build or validate the PhysicalRSI reading lists."""
import argparse
from datetime import date
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]

def load(name):
    return json.loads((ROOT / 'data' / (name + '.json')).read_text(encoding='utf-8'))

records, groups, survey = map(load, ['references', 'taxonomy', 'survey'])
items = {p['id']: p for p in records}
cited = {p['source_ref']: p for p in records if p['source_ref'] is not None}
total = len(cited)
tables = survey['tables']
sections = survey['sections']
table_files = {'I': 'agentic-architectures', 'II': 'robotic-self-improvement'}

topic_tables = {'2.3': 'I', '5': 'II'}

def topic_path(key):
    group_key = next((k for k in topic_tables if key == k or key.startswith(k + '.')), None)
    if group_key is None:
        return 'papers.md#' + anchor(key)
    stem = table_files[topic_tables[group_key]]
    return stem + '.md' + ('' if key == group_key else '#' + anchor(key))

def require(cond, message):
    if not cond:
        raise ValueError(message)

def anchor(key):
    return 'online' if key == 'online' else 'sec-' + key.replace('.', '-')

def label(key):
    if key == 'online':
        return 'Web'
    a = key.split('.')
    s = ('I','II','III','IV','V','VI','VII')[int(a[0])-1]
    if len(a) > 1:
        s += '-' + 'ABCD'[int(a[1])-1]
    if len(a) > 2 and a[2] != 'x':
        s += a[2]
    return s

BACK = '<p align="right">(<a href="#top">back to top</a>)</p>'

def entry(p, numbered=False):
    title = p['title'].replace('[',r'\[').replace(']',r'\]')
    alias = p.get('alias')
    if alias and alias.casefold() not in title.replace('π', 'pi').casefold():
        title += f" ({alias})"
    if p['kind']=='Paper':
        venue = p['venue']
        source = (venue + ' ' if ' ' in venue or '.' in venue else venue) + str(p['year'])
    else:
        source = f"{p['kind']} · {p['date']}"
    tags = [f'[[{source}]]({p["paper_url"]} "{p["date"]}")']
    seen = {p['paper_url']}
    for field, tag in [('code_url','Code'), ('project_url','Project')]:
        url = p.get(field)
        if not url or url in seen:
            continue
        seen.add(url)
        tags.append(f"[[{tag}]]({url})")
        address = urlsplit(url)
        if field=='code_url' and address.hostname=='github.com' and not numbered:
            repo = address.path.strip('/').removesuffix('.git')
            if re.fullmatch(r'[\w.-]+/[\w.-]+',repo):
                badge = f'https://img.shields.io/github/stars/{repo}.svg?style=social&label=Star'
                tags.append(f'[![GitHub stars]({badge})]({url})')
    n = p['source_ref']
    if n and not numbered:
        tags.append(f'<sup><a href="reference-index.md#ref-{n}">[{n}]</a></sup>')
    return title + ' ' + ' '.join(tags)

def dated(ids):
    return sorted((items[i] for i in ids), key=lambda p:(p['date'],-p['id']),reverse=True)

def walk_sections(nodes, depth=0):
    for node in nodes:
        yield node, depth
        for child in node.get('sections', []):
            if child['source_section'] == node['source_section'] and 'refs' in child:
                yield child, depth
            else:
                yield from walk_sections([child], depth + 1)

def validate():
    require(len(items)==len(records),'Duplicate catalog ID')
    require(len({p['paper_url'] for p in records})==len(records),'Duplicate source URL')
    require(set(cited)==set(range(1, survey['reference_count']+1)),'Missing PDF reference')
    require(total == sum(p['source_ref'] is not None for p in records),'Duplicate PDF number')
    require(len({p['bibtex_key'] for p in cited.values()}) == total,'Duplicate citation key')
    assigned = set()
    for part, depth in walk_sections(groups):
        key = part['source_section']
        require(key=='online' or sections[key]==part['title'], f'Wrong section title: {key}')
        if 'refs' in part:
            s, ids = key, part['refs']
            require(ids and len(set(ids))==len(ids),f'Empty subsection or duplicate in {s}')
            for i in ids:
                p = items[i]
                require((key=='online')==(p['kind']!='Paper'),f'Wrong source type for {i}')
                if key!='online' and p['source_ref']:
                    require(s in p['sections'] or (s=='5.1' and '5' in p['sections']),f'Check {s} / {i}')
                assigned.add(i)
    require(assigned == set(items),'Unclassified records: '+str(set(items)-assigned))
    for p in records:
        i=p['id']
        require(date.fromisoformat(p['date']).isoformat()==p['date'] and p['date_basis'],f'Check date {i}')
        for key in ('paper_url','project_url','code_url','date_source'):
            url=p.get(key)
            if url or key in ('paper_url','date_source'):
                u=urlsplit(url)
                require(u.scheme in ('http','https') and u.netloc and not re.search(r'\s',url),f'Bad URL {i}')
        require(all(s in sections for s in p['sections']),f'Unknown section for {i}')
        require(set(p['tables'])=={t for t,ns in tables.items() if p['source_ref'] in ns},f'Table mismatch {i}')
    for t,ns in tables.items():
        require(len(ns)==len(set(ns)) and set(ns)<=set(cited),f'Check Table {t}')

def topic_link(part, direct=False):
    k=part['source_section']
    target = topic_path(k) if direct else '#' + anchor(k)
    title = 'Benchmarks' if direct and k == '6.1' else part['title']
    return f"[{title}]({target})"

def outline(nodes, direct=False):
    lines = []
    seen = set()
    for node, depth in walk_sections(nodes):
        key = node['source_section']
        if key not in seen:
            lines.append('  ' * depth + '- ' + topic_link(node, direct))
            seen.add(key)
    return '\n'.join(lines)

def homepage():
    text = (ROOT / 'README.md').read_text(encoding='utf-8')
    start = '## Paper Collection\n'
    stop = '## Benchmarks and Datasets\n'
    require(text.count(start) == text.count(stop) == 1, 'Missing or duplicate README heading')
    before, rest = text.split(start)
    _, after = rest.split(stop)
    summary = (f'[All papers](./papers.md) · [Survey references ({total})](./reference-index.md) · '
               '[Technical blogs, news and releases](./papers.md#online)')
    listing = outline(groups, direct=True)
    for t, stem in table_files.items():
        for folder, ext in [('assets','png'),('docs','pdf')]:
            require((ROOT / folder / f'{stem}.{ext}').is_file(), f'Missing Table {t} {ext}')
    return before + start + '\n' + summary + '\n\n' + listing + '\n\n' + BACK + '\n\n' + stop + after

def catalog(topic=None):
    selected = [g for g in groups if topic is None or g['source_section']==topic]
    out = ['<a id="top"></a>']
    if topic:
        group = selected[0]
        t = topic_tables[topic]
        stem = table_files[t]
        out.extend([f"# {group['title']}",
                    f"**Table {t}** · {len(tables[t])} methods · [View PDF](docs/{stem}.pdf)",
                    f"[![Table {t}. {group['title']}](assets/{stem}.png)](docs/{stem}.pdf)",
                    '[Home](README.md#paper-collection) · [Paper Collection](papers.md) · [Reference Index](reference-index.md)'])
    else:
        out.extend(['# Paper Collection',
                    '[Home](README.md#paper-collection) · [Survey PDF](docs/survey.pdf) · [Reference Index](reference-index.md) · [Online sources](#online)'])
    out.append(outline(group['sections'] if topic else selected))
    for g in selected:
        key=g['source_section']
        if not topic:
            out.extend([f'<a id="{anchor(key)}"></a>',f"## {g['title']}"])
            if key in topic_tables:
                t=topic_tables[key]
                out.append(f"[Table {t}]({topic_path(key)}) · [PDF](docs/{table_files[t]}.pdf)")
        for part, depth in walk_sections(g['sections']):
            sub=part['source_section']
            if sub!=key:
                level = '#' * ((2 if topic else 3) + depth)
                pre={'5.2':'R1 · ','5.3':'R2 · ','5.4':'R3 · '}.get(sub,'')
                out.extend([f'<a id="{anchor(sub)}"></a>',f"{level} {pre}{part['title']}"])
            if 'refs' not in part:
                continue
            out.extend('- ' + entry(p) for p in dated(part['refs']))
            if topic:
                out.append(BACK)
        if not topic:
            out.append(BACK)
    out.append('[Home](README.md#paper-collection) · [Reference Index](reference-index.md)')
    return '\n\n'.join(out)+'\n'

def index():
    out=['<a id="top"></a>', '# Survey Reference Index',
         '[Home](README.md) · [Survey PDF](docs/survey.pdf) · [Paper Collection](papers.md)']
    starts=range(1,total+1,40)
    out.append(' · '.join(f'[{a}–{min(a+39,total)}](#ref-{a})' for a in starts))
    by_sec={node['source_section'] for node, _ in walk_sections(groups) if 'refs' in node}
    for a in starts:
        out.append(f'## References {a}–{min(a+39,total)}')
        for n in range(a,min(a+40,total+1)):
            p=cited[n]
            ls=[]
            for s in sorted(p['sections'],key=lambda x:tuple(x.split('.'))):
                tag=label(s)
                if s=='2.3.x':tag+=' (shared)'
                target='5.1' if s=='5' else s
                if p['kind']!='Paper':target='online'
                ls.append(f'[{tag}]({topic_path(target)})' if target in by_sec else tag)
            ls.extend(f'[Table {t}](docs/{table_files[t]}.pdf)' for t in p['tables'])
            out.append(f'<a id="ref-{n}"></a>**[{n}]** {entry(p, numbered=True)}<br/>\n' + ' · '.join(ls))
        out.append(BACK)
    return '\n\n'.join(out)+'\n'

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true',help='check files without modifying them')
    args=parser.parse_args()
    validate()
    files={'README.md':homepage(),'papers.md':catalog(),'reference-index.md':index()}
    for key,t in topic_tables.items():
        files[table_files[t] + '.md'] = catalog(key)
    for name,text in files.items():
        path=ROOT/name
        if args.check:
            require(path.read_text(encoding='utf-8')==text,f'Stale file: {name}')
        else:
            path.write_text(text,encoding='utf-8')
    print(f'{len(records)} records, {total} survey references, {len(groups)} categories.')

if __name__=='__main__':
    main()
