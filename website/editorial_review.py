#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Remove confirmed development commentary from README; report other candidates.

Dry run by default; --write applies only narrowly specified prose substitutions.
No research manuscript is edited. Audit histories and verification evidence stay.
"""
from pathlib import Path
import argparse
import difflib
import re

ROOT = Path(__file__).resolve().parents[1]
CHANGES = [
    ('## 2 December review: rendering, exact congruences and formal coverage',
     '## 2 December research update: exact congruences and formal coverage'),
    ("The [review report](reproducibility/AUDIT_2026-12-02.md) documents the repair of GitHub's forbidden-operator error and vertically stacked numbered equations. It also records corrected cross-references, native Word equation repairs, the print review, and the full verification rerun. The previous Markdown preview check preserved TeX but did not test GitHub's subsequent native MathML conversion; the new checks cover both stages.\n", ''),
    (' Their convenience formats have received the documented rendering repairs.', ''),
    ('It has been prepared and its constituent commands tested locally; a hosted GitHub Actions run will occur after the update is pushed. ', ''),
]
# Candidates only: a match can be a legitimate mathematical discussion.
CANDIDATE = re.compile(r'forbidden.operator|vertically stacked|rendering repairs?|(?:Word|Markdown|GitHub) (?:equation |math )?(?:rendering|repair|formatting|preview)|(?:previous|earlier) (?:chat|conversation|prompt)|as requested|user asked|copy.paste|publication workflow|document generation|formatting (?:bug|fix|issue)|print review|native MathML conversion', re.I)


def clean(text):
    changes = []
    for old,new in CHANGES:
        if old in text:
            text = text.replace(old,new,1)
            changes.append(old.splitlines()[0][:90])
        else:
            print('Not found (already cleaned or changed upstream):',old.splitlines()[0][:90])
    site_link = 'Read the [research website](https://desbiensl.github.io/AI_Developed_Finite_Field_Mathematics/) for the complete HTML manuscripts and mathematical notation.'
    section = '## Manuscripts and research supplements'
    if site_link not in text and section in text:
        text = text.replace(section, site_link + '\n\n' + section, 1)
        changes.append('Add a direct link to the research website')
    return text,changes


def scan(root, text):
    paths = [root/'README.md',root/'VERIFICATION.md',root/'PROVENANCE.md',root/'CITATION.md',root/'LICENSING.md']
    paths.extend(sorted((root/'Markdown').glob('*.md')))
    for folder in sorted((root/'research').glob('20*')):
        paths.extend(p for p in sorted(folder.glob('*.md')) if p.with_suffix('.pdf').exists() or p.with_suffix('.tex').exists())
    count = 0
    for path in paths:
        if not path.is_file():
            continue
        content = text if path == root/'README.md' else path.read_text(encoding='utf-8')
        for line_number,line in enumerate(content.splitlines(),1):
            if CANDIDATE.search(line):
                print(f'{path.relative_to(root)}:{line_number}: {line.strip()[:260]}')
                count += 1
    print(f'{count} editorial review candidates (not automatically deleted).')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true', help='apply confirmed README substitutions')
    args = parser.parse_args()
    path = ROOT/'README.md'
    old = path.read_text(encoding='utf-8')
    new,changes = clean(old)
    if old != new:
        print(''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile='README.md (current)',tofile='README.md (proposed)')))
        if args.write:
            path.write_text(new, encoding='utf-8')
            print(f'Applied {len(changes)} README prose changes. Refresh release checksums before committing.')
        else:
            print('Dry run. Use --write to apply the displayed changes.')
    print('\nEditorial review candidates in public-facing documents:')
    scan(ROOT,new)

if __name__ == '__main__':
    main()
