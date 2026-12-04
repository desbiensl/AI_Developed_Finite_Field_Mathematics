#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Build a static research site from the repository's maintained Markdown mirrors.

No equations are rewritten. The existing extraction and MathJax 4.1.3 renderer
are imported, not duplicated. Generated files live under build/ only.
"""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
from html import escape
import importlib.util
import json
from pathlib import Path
import posixpath
import re
import shutil
import sys
import tempfile
from urllib.parse import quote, unquote, urlsplit, urlunsplit
from xml.etree import ElementTree as ET

from bs4 import BeautifulSoup
from markdown_it import MarkdownIt
import yaml

ROOT = Path(__file__).resolve().parents[1]
SITE_TITLE = 'Explorations in finite-field mathematics'
BASE_URL = 'https://desbiensl.github.io/AI_Developed_Finite_Field_Mathematics/'
REPO_URL = 'https://github.com/desbiensl/AI_Developed_Finite_Field_Mathematics'
BRANCH = 'main'
SUPPORT = {
    'VERIFICATION.md': ('Verification register', 'Evidence, formal coverage and outstanding mathematical proof obligations.'),
    'PROVENANCE.md': ('Research provenance', 'The origin of the research and the roles of the human curator and AI mathematical contributor.'),
    'CITATION.md': ('Citation guide', 'Attribution and guidance for citing the research artifacts.'),
    'LICENSING.md': ('Reuse and licensing', 'Reuse terms for the manuscripts, software and supporting materials.'),
}
MARKER = re.compile(r'FFMATHPLACEHOLDER(\d{8})END')
FRONT = re.compile(r'\A(?:\ufeff)?---[ \t]*\r?\n(.*?)\r?\n(?:---|\.\.\.)[ \t]*(?:\r?\n|$)', re.S)
MATH_NS = 'http://www.w3.org/1998/Math/MathML'
MD = MarkdownIt('commonmark', {'html': True, 'breaks': False, 'typographer': False}).enable(['table', 'strikethrough'])


def esc(value):
    return escape(str(value), quote=True)


def repo_link(path='', directory=False):
    if not path or path == '.':
        return REPO_URL
    return f'{REPO_URL}/{"tree" if directory else "blob"}/{BRANCH}/{quote(path, safe="/")}'


def local_href(current, target):
    return quote(posixpath.relpath(target, posixpath.dirname(current) or '.'), safe='/')


def output_path(source):
    return 'index.html' if source == 'README.md' else str(Path(source).with_suffix('.html')).replace('\\', '/')


def load_checker(root):
    path = root / 'reproducibility/check_markdown_math.py'
    spec = importlib.util.spec_from_file_location('repository_math_checker', path)
    if not spec or not spec.loader:
        raise RuntimeError(f'Cannot import {path}')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def parse_front_matter(source):
    match = FRONT.match(source)
    if not match:
        return {}, source
    metadata = yaml.load(match[1], Loader=yaml.BaseLoader)
    if not isinstance(metadata, dict):
        raise ValueError('Expected YAML front matter to be a mapping')
    return metadata, source[match.end():]


@dataclass
class Prepared:
    source: str
    html: str
    records: list
    originals: list
    metadata: dict
    title: str
    subtitle: str
    toc: list


def marker(index):
    return f'FFMATHPLACEHOLDER{index:08d}END'


def strip_math(source, checker, filename):
    """Replace precisely the expressions recognized by the existing checker.

    Opaque placeholders prevent Markdown from interpreting TeX pipes, underscores,
    backslashes and angle brackets. Ordinary code fences and code spans are kept.
    """
    if MARKER.search(source):
        raise ValueError(f'{filename}: reserved placeholder in source')
    records, originals = [], []
    def replace(match):
        group, kind = None, 'inline'
        if match['fence']:
            if match['info'].strip() == 'math':
                group, kind = 'block', 'display'
        elif match['shielded'] is not None:
            group = 'shielded'
        elif match['display'] is not None:
            group, kind = 'display', 'display'
        elif match['inline'] is not None:
            group = 'inline'
        if group is None:
            return match[0]
        record = {'file': filename, 'line': source.count('\n', 0, match.start(group)) + 1,
                  'kind': kind, 'tex': match[group].strip()}
        if not record['tex']:
            raise ValueError(f'{filename}:{record["line"]}: empty math')
        i = len(records)
        records.append(record)
        originals.append(match[0])
        return '\n\n' + marker(i) + '\n\n' if group == 'block' else marker(i)
    masked = checker.TOKEN.sub(replace, source)
    expected = list(checker.source_math(source))
    actual = [(r['kind'], r['tex']) for r in records]
    if actual != expected:
        raise ValueError(f'{filename}: site and repository math extraction disagree')
    return masked, records, originals


def slugify(title):
    return re.sub(r'[^\w\- ]', '', title.lower()).replace(' ', '-')


def prepare(source, text, fallback_title, checker):
    metadata, body = parse_front_matter(text)
    masked, records, originals = strip_math(body, checker, source)
    # Front matter is metadata, not article body. Fail rather than lose its math.
    if list(checker.source_math(text)) != [(r['kind'], r['tex']) for r in records]:
        raise ValueError(f'{source}: mathematics in front matter or inconsistent extraction')
    env = {}
    tokens = MD.parse(masked, env)
    soup = BeautifulSoup(MD.renderer.render(tokens, MD.options, env), 'html.parser')
    headings = list(soup.find_all(re.compile(r'^h[1-6]$')))
    first = headings[0] if headings else None
    # The historical mirrors have YAML titles and use H1 for numbered sections.
    # The supplements can instead put their title in the first H1.
    first_text = first.get_text(' ', strip=True) if first else ''
    is_document_title = bool(first and first.name == 'h1' and not re.match(r'^(?:abstract\b|\d+(?:[. ]|$)|introduction\b|status\b|references\b)', first_text, re.I))
    title = str(metadata.get('title') or (first_text if is_document_title else fallback_title))
    subtitle = str(metadata.get('subtitle') or '')
    if MARKER.search(title) or MARKER.search(subtitle):
        raise ValueError(f'{source}: math in document title needs explicit metadata handling')
    # Preserve source-compatible heading IDs and normalize body outline below H1.
    # Derive source slugs from the actual heading Markdown, including math syntax.
    heading_sources = []
    for i, token in enumerate(tokens[:-1]):
        if token.type == 'heading_open' and tokens[i+1].type == 'inline':
            raw = tokens[i+1].content
            raw = MARKER.sub(lambda m: originals[int(m[1])], raw)
            raw = re.sub(r'!?\[([^\]]*)\]\([^)]*\)', r'\1', raw)
            raw = re.sub(r'<[^>]*>', '', raw)
            heading_sources.append(raw)
    if len(heading_sources) != len(headings):
        # Raw HTML headings have no Markdown token; use their visible labels.
        heading_sources = [MARKER.sub(lambda m: originals[int(m[1])], h.get_text()) for h in headings]
    used = set()
    # Existing explicit proposition/equation anchors are never rewritten.
    for node in soup.find_all(attrs={'id': True}):
        if node['id'] in used:
            raise ValueError(f'{source}: duplicate explicit anchor {node["id"]}')
        used.add(node['id'])
    for node in soup.find_all('a', attrs={'name': True}):
        used.add(node['name'])
    seen = Counter()
    toc = []
    has_h1_sections = any(h.name == 'h1' for h in headings if h is not first or not is_document_title)
    for h, raw in zip(headings, heading_sources):
        base = slugify(raw) or 'section'
        n = seen[base]
        seen[base] += 1
        anchor = base if not n else f'{base}-{n}'
        if not h.get('id'):
            if anchor in used:
                k = 1
                while f'{anchor}-{k}' in used:
                    k += 1
                anchor = f'{anchor}-{k}'
            h['id'] = anchor
            used.add(anchor)
        else:
            anchor = h['id']
        # Keep an anchor at the original document title location, but don't show
        # a redundant title under the site's own H1.
        if h is first and is_document_title and (not metadata.get('title') or first_text.casefold() == title.casefold()):
            replacement = soup.new_tag('span', id=anchor)
            h.replace_with(replacement)
            continue
        old = int(h.name[1])
        level = min(6, old + 1) if has_h1_sections else max(2, old)
        h.name = f'h{level}'
        label = MARKER.sub('[formula]', h.get_text(' ', strip=True))
        if level <= 3:
            toc.append((anchor, label, level))
    # Verify the markers really survived in visible text, not code or attributes.
    seen_markers = []
    for node in list(soup.find_all(string=MARKER)):
        if node.parent.name in {'code', 'pre', 'script', 'style'}:
            raise ValueError(f'{source}: math extracted inside non-math code/HTML')
        for m in MARKER.finditer(str(node)):
            i = int(m[1])
            seen_markers.append(i)
        if node.parent.name == 'p' and MARKER.fullmatch(node.parent.get_text(strip=True)):
            i = int(MARKER.fullmatch(node.parent.get_text(strip=True))[1])
            if records[i]['kind'] == 'display':
                node.parent.name = 'div'
                node.parent['class'] = ['math-display']
                node.parent['tabindex'] = '0'
                node.parent['role'] = 'region'
                node.parent['aria-label'] = 'Displayed equation'
    if sorted(seen_markers) != list(range(len(records))):
        raise ValueError(f'{source}: math placeholders lost or duplicated in Markdown conversion')
    for table in list(soup.find_all('table')):
        table.wrap(soup.new_tag('div', attrs={'class': 'table-scroll', 'tabindex': '0', 'role': 'region', 'aria-label': 'Data table'}))
    return Prepared(source, str(soup), records, originals, metadata, title, subtitle, toc)


def render_math(records, checker):
    if not records:
        return []
    result = checker.render(records, True)
    if (result.get('engine'), result.get('version'), result.get('output')) != ('MathJax', '4.1.3', 'native MathML'):
        raise ValueError(f'Unexpected math renderer: {result.get("engine")} {result.get("version")}')
    values = result['results']
    if len(values) != len(records):
        raise ValueError('MathJax result count mismatch')
    output = []
    for record, item in zip(records, values):
        if item.get('errors') or not item.get('mathml'):
            raise ValueError(f'{record["file"]}:{record["line"]}: {item.get("errors")}')
        mathml = item['mathml']
        tree = ET.fromstring(mathml)
        if tree.tag != f'{{{MATH_NS}}}math':
            raise ValueError(f'{record["file"]}:{record["line"]}: not native MathML')
        if any(n.tag.rsplit('}',1)[-1] in {'merror', 'mlabeledtr'} for n in tree.iter()):
            raise ValueError(f'{record["file"]}:{record["line"]}: invalid MathML')
        if (tree.get('display') == 'block') != (record['kind'] == 'display'):
            raise ValueError(f'{record["file"]}:{record["line"]}: MathML display mode mismatch')
        output.append(mathml)
    return output


def insert_math(html, values):
    # Preserve MathJax's XML verbatim, including namespace and attributes.
    seen = []
    def replace(m):
        i = int(m[1]); seen.append(i)
        return values[i]
    html = MARKER.sub(replace, html)
    if sorted(seen) != list(range(len(values))):
        raise ValueError('Final HTML math insertion count mismatch')
    return html


def edition_paths(source):
    path = Path(source)
    if path.parts[0] == 'Markdown':
        return {'PDF': f'PDF/{path.stem}.pdf', 'LaTeX': f'LaTeX/{path.stem}.tex', 'Word': f'Word/{path.stem}.docx'}
    return {k: path.with_suffix(ext).as_posix() for k, ext in [('PDF','.pdf'),('LaTeX','.tex'),('Word','.docx')]}


def discover_sources(root):
    sources = set()
    for tex in (root / 'LaTeX').glob('*.tex'):
        sources.add(f'Markdown/{tex.stem}.md')
    for directory in (root / 'research').glob('20*'):
        for path in directory.glob('*.md'):
            if path.with_suffix('.pdf').exists() or path.with_suffix('.tex').exists():
                sources.add(path.relative_to(root).as_posix())
    return sources


class Builder:
    def __init__(self, root, out, catalog, checker):
        self.root, self.out, self.catalog, self.checker = root, out, catalog, checker
        self.pages = {entry['source']: output_path(entry['source']) for entry in catalog}
        self.pages.update({name: output_path(name) for name in SUPPORT})
        self.pages['README.md'] = 'index.html'
        self.assets = set()
        self.report = {'pages': [], 'math_expressions': 0, 'engine': 'MathJax 4.1.3', 'output': 'native MathML'}

    def copy(self, path):
        rel = Path(path)
        source = (self.root / rel).resolve()
        if not source.is_relative_to(self.root) or not source.is_file():
            raise ValueError(f'Cannot publish missing/unsafe asset: {path}')
        dest = self.out / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, dest)
        self.assets.add(rel.as_posix())

    def rewrite_links(self, prepared):
        soup = BeautifulSoup(prepared.html, 'html.parser')
        current = output_path(prepared.source)
        for node, attr in [(n,'href') for n in soup.find_all('a', href=True)] + [(n,'src') for n in soup.find_all('img', src=True)]:
            value = node[attr]
            parts = urlsplit(value)
            if parts.scheme or parts.netloc:
                if parts.scheme.lower() not in {'http', 'https', 'mailto'} and not (attr == 'src' and parts.scheme == 'data'):
                    raise ValueError(f'{prepared.source}: unsupported URL scheme: {value}')
                continue
            if not parts.path:
                continue
            if parts.path.startswith('/'):
                raise ValueError(f'{prepared.source}: root-relative source link needs review: {value}')
            target = posixpath.normpath(posixpath.join(posixpath.dirname(prepared.source), unquote(parts.path)))
            resolved = (self.root / target).resolve()
            if not resolved.is_relative_to(self.root):
                raise ValueError(f'{prepared.source}: link escapes repository: {value}')
            if target == 'README.md' and parts.fragment and parts.fragment != 'manuscripts':
                # The research landing page intentionally has a different outline.
                # Preserve references to the repository README's original sections.
                dest = repo_link(target)
            elif target in self.pages:
                dest = local_href(current, self.pages[target])
            elif target in self.pages.values():
                dest = local_href(current, target)
            elif attr == 'src' or (resolved.is_file() and resolved.suffix.lower() in {'.pdf','.docx','.tex','.png','.jpg','.jpeg','.svg','.webp','.gif'}):
                self.copy(target)
                dest = local_href(current, target)
            else:
                if not resolved.exists():
                    raise ValueError(f'{prepared.source}: missing repository link: {value}')
                dest = repo_link(target, resolved.is_dir())
            parsed_dest = urlsplit(dest)
            node[attr] = urlunsplit((parsed_dest.scheme, parsed_dest.netloc, parsed_dest.path, parts.query, parts.fragment))
        return str(soup)

    def write(self, rel, content):
        target = self.out / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding='utf-8')

    def links(self, source, current):
        formats = edition_paths(source)
        for dest in formats.values():
            self.copy(dest)
        links = [f'<a href="{esc(local_href(current, dest))}">{label}</a>' for label,dest in formats.items()]
        links.append(f'<a href="{esc(repo_link(source))}">Markdown on GitHub</a>')
        return ''.join(links)

    def shell(self, path, title, description, body, kind='article'):
        canonical = BASE_URL + ('' if path == 'index.html' else quote(path, safe='/'))
        href = lambda target: esc(local_href(path,target))
        full_title = SITE_TITLE if path == 'index.html' else f'{title} | {SITE_TITLE}'
        return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(full_title)}</title><meta name="description" content="{esc(description)}">
<link rel="canonical" href="{esc(canonical)}"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(description)}"><meta property="og:url" content="{esc(canonical)}"><meta property="og:type" content="website">
<link rel="stylesheet" href="{href('assets/style.css')}"></head>
<body><a class="skip" href="#main">Skip to content</a><header class="site-header"><div class="bar"><a class="brand" href="{href('index.html')}">Finite-field mathematics</a><nav class="nav" aria-label="Main navigation"><a href="{href('index.html')}#manuscripts">Research</a><a href="{href('VERIFICATION.html')}">Verification</a><a href="{href('PROVENANCE.html')}">Provenance</a><a href="{esc(REPO_URL)}">GitHub</a></nav></div></header>
<main id="main" class="{esc(kind)}">{body}</main>
<footer class="site-footer"><div class="bar"><p>Louis Desbiens, curator · OpenAI’s ChatGPT, mathematical development<br>Proposed results; independent specialist review pending.</p><p><a href="{href('CITATION.html')}">Citation</a> · <a href="{href('LICENSING.html')}">Licensing</a> · <a href="{esc(REPO_URL)}">Repository</a></p></div></footer></body></html>'''

    def build(self):
        expected = discover_sources(self.root)
        registered = {a['source'] for a in self.catalog}
        if len(registered) != len(self.catalog) or len({a['number'] for a in self.catalog}) != len(self.catalog):
            raise ValueError('Duplicate catalog number/source')
        if expected != registered:
            raise ValueError(f'Catalog mismatch. Missing: {sorted(expected-registered)}; extra: {sorted(registered-expected)}')
        for source in self.pages:
            if not (self.root / source).is_file():
                raise ValueError(f'Missing source: {source}')
        prepared, all_records = {}, []
        titles = {e['source']: e['title'] for e in self.catalog}
        titles.update({p: t[0] for p,t in SUPPORT.items()})
        for source, title in titles.items():
            item = prepare(source, (self.root / source).read_text(encoding='utf-8'), title, self.checker)
            prepared[source] = item
            all_records.extend(item.records)
        mathml = render_math(all_records, self.checker)
        offset = 0
        for source, item in prepared.items():
            path = output_path(source)
            count = len(item.records)
            html = insert_math(self.rewrite_links(item), mathml[offset:offset+count])
            offset += count
            toc = ''
            if item.toc:
                toc = '<details class="toc" open><summary>Contents</summary><ul>' + ''.join(f'<li class="{"sub" if level == 3 else ""}"><a href="#{esc(quote(anchor))}">{esc(label)}</a></li>' for anchor,label,level in item.toc) + '</ul></details>'
            subtitle = f'<p class="subtitle">{esc(item.subtitle)}</p>' if item.subtitle else ''
            if item.metadata.get('date'):
                subtitle += f'<p class="credits">{esc(item.metadata["date"])}</p>'
            entry = next((e for e in self.catalog if e['source'] == source), None)
            if entry:
                label = f'Research manuscript {entry["number"]}' if int(entry['number']) <= 5 else (f'Research companion {entry["number"]}' if int(entry['number']) <= 7 else f'Research supplement {entry["number"]}')
                downloads = '<nav class="downloads" aria-label="Document formats">'+self.links(source,path)+'</nav>'
                status = '<p class="status">Candidate mathematical results and proposed proofs; independent specialist review is pending. See the <a href="'+esc(local_href(path,'VERIFICATION.html'))+'">verification register</a> for the scope of the evidence.</p>'
                description = entry['description']
            else:
                label, downloads, status = 'Research documentation', '', ''
                description = SUPPORT[source][1]
            body = f'<p class="eyebrow">{esc(label)}</p><h1>{esc(item.title)}</h1>{subtitle}{status}{downloads}{toc}<article class="article-body">{html}</article><p class="source-link"><a href="{esc(repo_link(source))}">View maintained source on GitHub</a></p>'
            self.write(path,self.shell(path,item.title,description,body))
            self.report['pages'].append({'source':source,'output':path,'math':count})
        self.home(prepared)
        (self.out / 'assets').mkdir(exist_ok=True)
        shutil.copy2(self.root / 'website/assets/style.css', self.out / 'assets/style.css')
        self.assets.add('assets/style.css')
        # Preserve the existing Google Search Console ownership file verbatim.
        for verification in self.root.glob('google*.html'):
            if re.fullmatch(r'google[0-9a-f]+\.html', verification.name):
                self.copy(verification.name)
        self.write('.nojekyll','')
        self.write('README.html','<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Research collection</title><link rel="canonical" href="'+BASE_URL+'"><meta http-equiv="refresh" content="0; url=index.html"></head><body><a href="index.html">Research collection</a></body></html>')
        urls = [BASE_URL] + [BASE_URL+quote(path,safe='/') for path in sorted(self.pages.values()) if path != 'index.html']
        self.write('sitemap.xml','<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{esc(url)}</loc></url>\n' for url in urls)+'</urlset>\n')
        # A project-level robots.txt is not host-level robots policy; the sitemap
        # should be submitted via Search Console at the project URL prefix.
        self.report['math_expressions'] = len(all_records)
        self.report['assets'] = sorted(self.assets)
        self.validate()
        return self.report

    def home(self, prepared):
        sections = [('Principal manuscripts',1,5),('Research companions',6,7),('Research supplements',8,999)]
        listing = []
        for heading,start,end in sections:
            rows = []
            for entry in self.catalog:
                number = int(entry['number'])
                if not start <= number <= end:
                    continue
                source = entry['source']
                current = 'index.html'
                title = prepared[source].title
                rows.append(f'<li><span class="paper-number">{esc(entry["number"])}</span><div><h3><a href="{esc(local_href(current,output_path(source)))}">{esc(title)}</a></h3><p>{esc(entry["description"])}</p><div class="paper-links"><a href="{esc(local_href(current,output_path(source)))}">Read article</a>{self.links(source,current)}</div></div></li>')
            if rows:
                listing.append(f'<section><h2>{heading}</h2><ol class="paper-list">'+''.join(rows)+'</ol></section>')
        body = f'''<p class="eyebrow">Research collection</p><h1>{SITE_TITLE}</h1>
<p class="lead">AI-developed investigations in elliptic curves, finite-field character sums, algebraic dynamics and spectral distribution laws.</p>
<p class="credits">Louis Desbiens — human initiator and curator<br>OpenAI’s ChatGPT — mathematical development</p>
<p class="status">The manuscripts contain candidate results, proposed proofs and reproducible computational or formal checks. Independent specialist review is pending. Computational verification is limited to the documented inputs; formal verification is limited to the stated declarations.</p>
<section id="manuscripts" aria-label="Research manuscripts">{''.join(listing)}</section>
<section><h2>Verification and research provenance</h2><p>Review the <a href="VERIFICATION.html">verification register</a> for evidence and open proof obligations, the <a href="PROVENANCE.html">provenance statement</a> for contributor roles, and the <a href="CITATION.html">citation guide</a> for attribution. The <a href="{esc(repo_link('computational-checks',True))}">computational checks</a> and <a href="{esc(repo_link('formal',True))}">Lean project</a> are available in the repository.</p><p>Independent mathematical assessment and documented corrections are welcome. No institutional endorsement or independent certification is claimed.</p></section>'''
        self.write('index.html', self.shell('index.html', SITE_TITLE, 'Research manuscripts on elliptic curves, finite-field character sums, polynomial osculation, Kummer sequences and spectral laws, with reproducible verification evidence.',body,'home'))

    def validate(self):
        docs = {}
        for rel in self.pages.values():
            soup = BeautifulSoup((self.out / rel).read_text(encoding='utf-8'), 'html.parser')
            ids = [n['id'] for n in soup.find_all(attrs={'id':True})]
            ids += [n['name'] for n in soup.find_all('a', attrs={'name':True}) if n.get('name') != n.get('id')]
            if len(ids) != len(set(ids)):
                raise ValueError(f'{rel}: duplicate HTML anchor')
            if len(soup.find_all('h1')) != 1:
                raise ValueError(f'{rel}: expected one H1')
            docs[rel] = (soup,set(ids))
        for rel,(soup,ids) in docs.items():
            for node,attr in [(n,'href') for n in soup.find_all('a',href=True)]+[(n,'src') for n in soup.find_all('img',src=True)]+[(n,'href') for n in soup.find_all('link',href=True)]:
                parts = urlsplit(node[attr])
                if parts.scheme or parts.netloc:
                    continue
                target = posixpath.normpath(posixpath.join(posixpath.dirname(rel),unquote(parts.path))) if parts.path else rel
                if not (self.out / target).is_file():
                    raise ValueError(f'{rel}: missing published link {node[attr]}')
                if parts.fragment and target in docs and unquote(parts.fragment) not in docs[target][1]:
                    raise ValueError(f'{rel}: missing published anchor {node[attr]}')
            if soup.find('merror') or soup.find('mlabeledtr'):
                raise ValueError(f'{rel}: invalid MathML in output')
        for page in self.report['pages']:
            actual = len(docs[page['output']][0].find_all('math'))
            if actual != page['math']:
                raise ValueError(f'{page["output"]}: {actual} MathML elements, expected {page["math"]}')
        self.report['status'] = 'PASS'
        self.report['html_pages'] = len(docs)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=ROOT/'build/site')
    args = parser.parse_args()
    out = args.output.resolve()
    build = (ROOT/'build').resolve()
    if not out.is_relative_to(build) or out == build:
        parser.error('Output must be a subdirectory of the repository build directory')
    build.mkdir(exist_ok=True)
    catalog = json.loads((ROOT/'website/articles.json').read_text(encoding='utf-8'))
    checker = load_checker(ROOT)
    with tempfile.TemporaryDirectory(prefix='website-',dir=build) as tmp:
        staged = Path(tmp)/'site'; staged.mkdir()
        report = Builder(ROOT,staged,catalog,checker).build()
        out.parent.mkdir(parents=True,exist_ok=True)
        if out.exists():
            shutil.rmtree(out)
        staged.replace(out)
    (build/'website-report.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    print(f'{report["html_pages"]} HTML pages, {report["math_expressions"]} native MathML expressions; links and anchors validated. Output: {out}')

if __name__ == '__main__':
    try:
        main()
    except (OSError,ValueError,RuntimeError,ET.ParseError,yaml.YAMLError) as exc:
        print(f'Website build failed: {exc}',file=sys.stderr)
        raise SystemExit(1)
